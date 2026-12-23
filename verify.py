"""Check the published tables, case decisions and source-data conventions offline."""
import csv
import json
import math
from pathlib import Path
import re
import sqlite3

import numpy as np
import pandas as pd

from dashboard.ads_library import FILES, library

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
# Each study has a spend plan.
FOLDERS = sorted(p for p in ROOT.glob("[0-9][0-9]-*") if (p / "outputs" / "plan.csv").is_file())
assert len(FOLDERS) == 10


def table(number, name):
    return pd.read_csv(FOLDERS[number-1] / "outputs" / f"{name}.csv")


def close(left, right):
    assert math.isclose(left, right, rel_tol=1e-6, abs_tol=1e-6), (left, right)


def source_checks():
    db = sqlite3.connect(":memory:", uri=True)
    for f in DATA.glob("*.sqlite"):
        db.execute(f"ATTACH DATABASE ? AS src_{f.stem}", (f.as_uri()+"?mode=ro",))
    # The null-date caveat must be reviewed if the source snapshot changes.
    for name, value in [("outcome_reports", "count"), ("secondary_reports", "numerator")]:
        assert not db.execute(f"SELECT 1 FROM {name} WHERE {value} IS NOT NULL "
                              "AND settles_on IS NOT NULL LIMIT 1").fetchone()
    # Check the whole ten-brand coverage separately from the chosen deliveries.
    brands = [table(i, "results").brand.iloc[0] for i in range(1, 11)]
    coverage = db.execute("""SELECT brand, COUNT(*) FROM video_segment_metrics
        JOIN delivery_report USING (delivery_id) JOIN ads USING (ad_id)
        WHERE brand IN (?,?,?,?,?,?,?,?,?,?) GROUP BY brand""", brands)
    assert dict(coverage) == {"Starbucks":64, "Samsung":44, "Cursor":44}
    return db


def check_reports(db, rows):
    assert rows.delivery_id.is_unique
    for r in rows.itertuples():
        # Independent lookups protect against fan-out, leakage and wrong event names.
        spend, = db.execute("SELECT spend_usd FROM delivery_report WHERE delivery_id=?",
                            (r.delivery_id,)).fetchone()
        close(spend, r.spend_usd)
        report = db.execute("""SELECT report_id, count, settles_on FROM outcome_reports
            WHERE delivery_id=? AND stage='outcome' AND event=? AND reported_on<=?
            ORDER BY reported_on DESC, report_id DESC LIMIT 1""",
            (r.delivery_id, r.success_event, r.as_of)).fetchone()
        assert r.outcome_id == report[0]
        if report[2] and report[2] > r.as_of:
            assert pd.isna(r.reported_outcomes) and r.outcome_status=="pending"
        else:
            close(r.reported_outcomes, report[1])
        assert pd.isna(r.confirmed_outcomes) and pd.isna(r.confirmed_cpa_usd)
        if pd.isna(r.reported_outcomes) or r.reported_outcomes==0:
            assert pd.isna(r.cpa_usd)
        else:
            close(r.cpa_usd, spend/r.reported_outcomes)
        review = db.execute("""SELECT report_id,numerator,denominator,settles_on FROM secondary_reports
            WHERE delivery_id=? AND metric=? AND reported_on<=?
            ORDER BY reported_on DESC,report_id DESC LIMIT 1""",
            (r.delivery_id, r.secondary_metric, r.as_of)).fetchone()
        assert r.guardrail_id == review[0]
        if review[1] is None or not review[2] or (review[3] and review[3]>r.as_of):
            assert pd.isna(r.guardrail_pct) and pd.isna(r.passes)
        else:
            rate = 100 * review[1] / review[2]
            close(r.guardrail_pct, rate)
            assert r.secondary_operator=="<=" and r.passes == (rate<=r.secondary_limit_pct)
        if r.cost_rank==1 and r.passes==0:
            assert r.cheapest_fails==1


def check_plan(rows, plan, examples):
    assert not plan.duplicated(["case_id","scope_id"]).any()
    assert set(plan.case_id)==set(rows.case_id)
    for case, parts in plan.groupby("case_id"):
        first = parts.iloc[0]
        close(parts.conditional_usd.sum()+first.case_balance_usd, first.budget_usd)
        close(parts.strict_usd.sum()+first.strict_balance_usd, first.budget_usd)
        assert first.case_balance_usd >= 0 and (parts.strict_usd==0).all()
        if pd.notna(first.shared_cap_usd):
            assert parts.conditional_usd.sum() <= first.shared_cap_usd
        for p in parts.itertuples():
            row = rows[(rows.scope_id==p.scope_id) & (rows.ad_id==p.ad_id)].iloc[0]
            assert row.eligible and row.reported_decision=="clears" and row.passes==1
            assert p.conditional_usd <= row.scope_cap_usd
            if pd.notna(row.ad_cap_usd):
                assert p.conditional_usd <= row.ad_cap_usd
            if pd.notna(row.remaining_capacity):
                assert p.conditional_usd/row.cpa_usd <= row.remaining_capacity
        if case in examples:
            expected = {(v["scope"]["scope_id"],v["ad_variant_id"]):v["allocation_usd"]
                        for v in json.loads(examples[case]["allocations_json"])}
            assert expected=={(v.scope_id,v.ad_id):v.conditional_usd for v in parts.itertuples()}
            close(first.case_balance_usd, float(examples[case]["unallocated_budget_usd"]))


def check_findings():
    assert table(1, "arms").demos.tolist()==[44,100,33,75]
    assert table(2, "economics").contribution_usd.dropna().tolist()==[4819.36,4259.36,3058.44,3538.44]
    assert table(3, "headroom").scope_room_usd.tolist()==[0,3]
    assert table(4, "moments").cta_clicks.tolist()==[14,36,15,8]
    close(table(4, "seconds").cta_clicks.sum(),73)
    assert table(5, "placement_review").query("delivery_id=='delivery_20'").eligible.iloc[0]==0
    assert table(6, "audit").finding.tolist()[::2]==["final zero after review","await review"]
    assert table(7, "funnel").iloc[0][["views","clicks","bookings","drives"]].tolist()==[46376,962,294,89]
    assert table(8, "plan").conditional_usd.tolist()==[70,35]
    assert not table(8, "event_inventory").event.str.contains("install").any()
    audit = table(9, "reconciliation")
    assert audit.stacked_snapshots.sum()==212 and audit.reported_outcomes.sum()==120
    close(audit.spend_usd.sum(),777.76)
    close(audit.repeated_spend_usd.sum(),1944.4)
    assert table(10, "plan").ad_id.tolist()==["ad_135","ad_137"]
    for i in [3,4,10]:
        segments = table(i,"segments")
        assert all((DATA / file).is_file() for file in segments.media_path)
        assert (segments.segment_end_ms<=1000*segments.file_seconds+1).all()


def check_report():
    export = pd.read_csv(ROOT / "dashboard/portfolio_results.csv")
    assert len(export) == 113 and export.case_id.nunique() == 14 and export.brand.nunique() == 10
    for i in range(1, 11):
        part = export[export.study==i]
        raw = table(i, "results")
        assert len(part)==len(raw) and set(part.brand)==set(raw.brand)
        close(part.spend_usd.sum(), raw.spend_usd.sum())
        close(part.clicks.sum(), raw.clicks.sum())
        close(part.planned_budget_usd.sum(), table(i, "plan").conditional_usd.sum())
    assert not export.loc[export.decision != "clears","planned_budget_usd"].any()
    for film in ("starbucks", "renault", "fanout"):
        assert (ROOT / "docs" / "motion" / f"{film}.mp4").stat().st_size > 0


def check_site():
    """The ads library matches the data, the site's figures hold, and its local links resolve."""
    ads = library()
    for name, build in FILES.items():
        assert (ROOT / name).read_text(encoding="utf-8") == build(ads), f"{name} is stale: run dashboard/ads_library.py"
    export = pd.read_csv(ROOT / "dashboard/portfolio_results.csv")
    open_rows = export[~export.decision.isin(["ineligible", "closed"])]
    audiences = open_rows[["case_id", "region", "channel"]].drop_duplicates()
    traps = open_rows[(open_rows.cost_rank == 1) & (open_rows.passes_quality == 0)]
    assert (len(ads), len(traps), len(audiences)) == (34, 8, 20)  # the numbers in README.md and docs/index.html
    # The cheapest-against-picked examples on the front page
    for region, brand, cheap, pick in [("Boston", "Starbucks", (6.00, 12), (9.00, 4)),
                                       ("Texas", "Samsung", (3.65, 19.05), (4.92, 7.14)),
                                       ("Greater London", "Renault", (4.50, 20), (5.92, 7.7))]:
        rows = open_rows[(open_rows.region == region) & (open_rows.brand == brand)]
        for part, (cost, rate) in [(rows[rows.cost_rank == 1], cheap), (rows[rows.planned_budget_usd > 0], pick)]:
            row, = part.itertuples()
            assert abs(row.cost_per_outcome_usd - cost) < .0051 and abs(row.quality_pct - rate) < .051, (brand, row)
    pages = {p.name: p.read_text(encoding="utf-8") for p in (ROOT / "docs").glob("*.html")}
    ids = {name: set(re.findall(r'\bid="([^"]+)"', html)) for name, html in pages.items()}
    ids["library.html"] |= {a["id"] for a in ads}  # cards are drawn by library.js
    for name, html in pages.items():
        markup = re.sub(r"<script>.*?</script>", "", html, flags=re.S)
        for ref in re.findall(r'(?:href|src|poster)="([^"]+)"', markup):
            if re.match(r"\w+:", ref):
                continue
            path, _, anchor = ref.partition("#")
            path = path.split("?")[0]
            target = name if path == "" else "index.html" if path == "./" else path
            assert (ROOT / "docs" / target).exists(), (name, ref)
            assert not anchor or anchor in ids[target], (name, ref)


# Claims check: every number in a headline (callout lines and the root "Key finding" column)
# must come from that study's CSVs, or from a generic derivation of them (see claim_pool).
# Exceptions: {(file relative to repo, number as written): reason}. Keep this short and justified.
CLAIMS_ALLOW = {}
RAND = 17.46  # ZAR per USD used in the prose
MONTH = r"(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\w*"


def numbers(text):
    """(token, value, decimals, is_rand, is_pct) for each figure; skips years, dates, times, '01' and 'Fold8'."""
    text = re.sub(rf"\b\d{{1,2}}:\d\d\b|\b\d{{1,2}} {MONTH}|{MONTH} \d{{1,2}}\b|\b\d{{4}}-\d\d-\d\d\b", " ", text)
    found = []
    for m in re.finditer(r"(?<![\w.])(R|\$|USD ?)?(\d{1,3}(?:,\d{3})+|\d+)(\.\d+)?(%)?", text):
        digits = m.group(2)
        if (m.group(1) is None and re.fullmatch(r"(19|20)\d\d", digits)) or re.fullmatch(r"0\d+", digits):
            continue
        found.append((m.group(0), float((digits + (m.group(3) or "")).replace(",", "")),
                      len(m.group(3) or ".") - 1, m.group(1) == "R", m.group(4) == "%"))
    return found


assert numbers("$480 (about R8,380)") == [("$480", 480, 0, False, False), ("R8,380", 8380, 0, True, False)]
assert [n[1] for n in numbers("36 of 73 clicks, 16% on 19 August at 00:03 in 2026, Fold8")] == [36, 73, 16]
assert numbers("reached 19.05%")[0][1:] == (19.05, 2, False, True)


def claim_pool(folder):
    """Every CSV value, plus derivations from up to 12 values of one column or row within one case_id: the difference, sum and percent change
    of two values in one column, or, in tables of up to 12 rows, one column as a % of another in one row. Rand claims are USD x 17.46,
    rounded to the nearest R10 or (the prose is not consistent) the nearest R1."""
    base, derived, pct = [], [], []
    for path in (folder / "outputs").glob("*.csv"):
        if not path.is_file():
            continue
        raw = pd.read_csv(path)
        df = raw.apply(pd.to_numeric, errors="coerce")
        base.append(df.to_numpy().ravel())
        pct += [df[c].to_numpy() for c in df if "pct" in c]
        # Compare within one request (case_id) when the table has several.
        for part in ([df.loc[g.index] for _, g in raw.groupby("case_id")] if "case_id" in raw else [df]):
            for axis, frame in enumerate((part, part.T)):
                for _, col in frame.items():
                    v = col.dropna().to_numpy()
                    if len(v) > 12 or (axis and len(raw) > 12):  # shortcut: long lists give so many pairs that any number would match
                        continue
                    a, b = v[:, None], v[None, :]
                    with np.errstate(all="ignore"):
                        ratio = a / b
                    if axis == 0:  # down a column: difference, sum, percent change
                        derived += [abs(a - b).ravel(), (a + b).ravel()]
                        pct.append(100 * abs(1 - ratio).ravel())
                    else:  # along a row: one column as a % of another (a rate)
                        pct.append(100 * ratio.ravel())
    pct = np.concatenate(pct)
    base = np.concatenate(base)
    base = np.unique(base[np.isfinite(base)])
    derived = np.concatenate(derived)
    derived = np.unique(derived[np.isfinite(derived)])
    usd = np.concatenate([base, derived])
    rand = usd * RAND
    return base, np.unique(np.concatenate([base, derived])), np.unique(pct[np.isfinite(pct)]), np.unique(np.concatenate([np.round(rand, -1), np.round(rand)]))


def claim_ok(pool, value, decimals, is_rand, is_pct):
    base, every, pct, rand = pool
    tol = 0.5 * 10 ** -decimals + 1e-9
    for sample in ([rand, base] if is_rand else [pct, base * 100] if is_pct else [every]):  # base*100: a fraction shown as %
        i = np.searchsorted(sample, value - tol)
        if i < len(sample) and sample[i] <= value + tol:
            return True
    return False


def check_claims():
    studies = {int(p.name[:2]): p for p in ROOT.glob("[0-9][0-9]-*")}
    pools, lines = {}, []
    for n, folder in studies.items():
        for name in ("CASE_STUDY.md", "README.md"):
            for i, line in enumerate((folder / name).read_text(encoding="utf-8").splitlines(), 1):
                if line.startswith("> **"):
                    lines.append((n, folder / name, i, line))
    for i, line in enumerate((ROOT / "README.md").read_text(encoding="utf-8").splitlines(), 1):
        row = re.match(r"\| (\d\d) \|", line)
        if row:
            lines.append((int(row.group(1)), ROOT / "README.md", i, line.rstrip("| ").rsplit("|", 1)[1]))
    bad = []
    for n, path, i, line in lines:
        pool = pools.setdefault(n, claim_pool(studies[n]))
        rel = path.relative_to(ROOT).as_posix()
        for token, value, decimals, is_rand, is_pct in numbers(line):
            if not claim_ok(pool, value, decimals, is_rand, is_pct) and (rel, token) not in CLAIMS_ALLOW:
                bad.append(f'{rel}:{i}  {token}  "{line.strip()}"')
    assert not bad, f"{len(bad)} headline numbers not tied to the data:\n" + "\n".join(bad)
    return len(lines)


def main():
    db = source_checks()
    with (DATA/"sample_output.csv").open(encoding="utf-8") as f:
        examples={row["case_id"]:row for row in csv.DictReader(f)}
    decisions = set()
    for i, project in enumerate(FOLDERS,1):
        assert project.name.startswith(f"{i:02d}-")
        for name in ("README.md","CASE_STUDY.md","analysis.py","queries.sql"):
            assert (project/name).is_file()
        charts=list((project/"outputs").glob("*.png"))
        assert len(charts)>=2 and all(f.read_bytes().startswith(b"\x89PNG") for f in charts)
        rows = table(i, "results")
        check_reports(db,rows)
        check_plan(rows,table(i,"plan"),examples)
        decisions.update(rows.case_id)
    for doc in [ROOT/"README.md", *ROOT.glob("*/*.md")]:
        if doc.parent.name == "launch-kit":
            continue
        for href in re.findall(r"\]\(([^)]+)\)", doc.read_text(encoding="utf-8")):
            if "://" not in href and not href.startswith("#"):
                assert (doc.parent/href.split("#")[0]).exists(), (doc,href)
    check_findings()
    check_report()
    check_site()
    claims = check_claims()
    print(f"Passed {len(FOLDERS)} exercises, dashboard export, {len(decisions)} requests, "
          f"{len(decisions.intersection(examples))} worked allocation checks, the ads library, all local links and {claims} headline claims.")


if __name__=="__main__":
    main()
