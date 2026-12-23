"""Write docs/ads-data.js (the site's ads library) and ADS.md from the dataset and the reporting table."""
from pathlib import Path
import json
import sqlite3

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://shotbylu.github.io/marketing-with-claude-code-and-codex/docs/library.html"
# What each brief counts as a result, and what its quality limit measures.
WORDS = {
    "Ramp": ("qualified attended demo", "no-shows"), "Target": ("fulfilled unit", "late deliveries"),
    "Samsung": ("kept order", "returns"), "Starbucks": ("first order", "uninstalls"),
    "IKEA": ("kit request", "rejections"), "NVIDIA": ("confirmed download", "failed deliveries"),
    "Renault": ("attended test drive", "no-shows"), "LinkedIn": ("first publication", "failed publications"),
    "Fanout": ("first cross-post", "failed publications"), "Cursor": ("passing review", "failed tests"),
}
ALT = {
    "ai-cost-ownership": "Ramp ad: AI costs. Clearer ownership. A spend card for the week.",
    "ai-spend-visibility": "Ramp ad: AI spend changed. Know why. A token spend dashboard.",
    "airpods-max-product-still": "Two white earbuds on a white background.",
    "airpods-max-sound-waves": "AirPods Max 2 headphones with colours rippling out like sound waves.",
    "apple-holiday-assortment": "Give the gift of whoa! iPhones, an iPad with keyboard and an AirTag.",
    "apple-watch-series-12": "Two Apple Watch Series 12 models under a heart rate sensing headline.",
    "free-kit-family-context": "Anchoring furniture keeps homes safer. An adult holding a drill beside a child with blocks.",
    "wall-anchoring-dresser": "Anchoring furniture keeps homes safer. An adult steadies a tipping dresser with open drawers.",
    "wall-anchoring-family-safety": "Anchoring furniture keeps homes safer. An adult steadies a tipping dresser with open drawers.",
    "wall-anchoring-general": "An adult steadies a tipping dresser with open drawers. No headline on the image.",
    "ai-factory-build": "A technician fits a panel to a server rack.",
    "ai-factory-roi": "A long aisle of server racks in a data centre.",
    "discover-kangoo": "A white Renault Kangoo Van in a studio.",
    "kangoo-electric-test-drive": "A white Renault Kangoo E-Tech Electric parked outside a building.",
    "designed-to-work": "Cut the bull$pend. A person lies sideways in an armchair with a laptop.",
    "views-without-conversions": "Cut the bull$pend. A person holds a mug and looks up, unconvinced.",
}


def verdict(rows, outcome, check):
    """One short line per audience, from the decisions in the reporting table."""
    many = rows.case_id.nunique() > 1
    lines = []
    for r in rows.itertuples():
        place = r.region + (f" (case {r.case_id[5:]})" if many else "")
        cost = f"${(r.cost_per_outcome_usd or 0) + 1e-9:.2f}"  # round half up, as the studies do
        quality = f"{r.quality_pct:.1f}% {check} against {'an' if r.quality_limit_pct in (8, 18) else 'a'} {r.quality_limit_pct:g}% limit"
        if r.planned_budget_usd > 0:
            lines.append((0, f"Picked for {place}: {cost} per {outcome}, {quality}."))
        elif r.decision == "fails":
            cheap = f"the cheapest at {cost} per {outcome}, but " if r.cost_rank == 1 else ""
            lines.append((1, f"Rejected in {place}: {cheap}{quality}."))
        elif r.decision == "clears":
            lines.append((2, f"Passed in {place}, but another ad won."))
        elif r.decision == "zero outcomes":
            lines.append((3, f"Zero {outcome}s in {place} after review."))
        elif r.decision == "pending":
            lines.append((4, f"Still awaiting review in {place}."))
        elif r.decision == "closed":
            lines.append((5, f"No budget room in {place}."))
    return [text for _, text in sorted(lines)] or ["Its audience was not approved, so it gets no budget."]


def library():
    table = pd.read_csv(ROOT / "dashboard/portfolio_results.csv")
    folders = {int(p.name[:2]): p.name for p in ROOT.glob("[0-9][0-9]-*")}
    db = sqlite3.connect((ROOT / "data/ads.sqlite").as_uri() + "?mode=ro", uri=True)
    ads = []
    for ad_id, rows in table.groupby("ad_id", sort=False):
        copy, cta, media, brand = db.execute(
            "SELECT ad_copy, cta, media_path, brand FROM ads WHERE ad_id=?", (ad_id,)).fetchone()
        assert set(rows.brand) == {brand}, ad_id
        assert not media or (ROOT / "data" / media).is_file(), media
        kind = "Copy" if not media else "Video" if media.endswith(".mp4") else "Image"
        alt = next(v for k, v in ALT.items() if Path(media).name.startswith(k)) if kind == "Image" else ""
        ads.append(dict(id=ad_id, brand=brand, study=folders[rows.study.iloc[0]], format=kind, media=media, alt=alt,
                        copy=copy, cta=cta, outcome=WORDS[brand][0], check=WORDS[brand][1],
                        read=verdict(rows, *WORDS[brand]),
                        rows=json.loads(rows[["region", "platform", "audience", "spend_usd", "spend_zar", "impressions",
                                              "clicks", "reported_outcomes", "cost_per_outcome_usd", "quality_pct",
                                              "quality_limit_pct", "decision", "planned_budget_usd"]]
                                        .to_json(orient="records"))))
    return ads


def script(ads):
    rows = ",\n".join(json.dumps(a, ensure_ascii=False) for a in ads)
    return f"// Generated by dashboard/ads_library.py. Do not edit by hand.\nconst ADS=[\n{rows}\n];\n"


def markdown(ads):
    count = {k: sum(a["format"] == k for a in ads) for k in ("Video", "Image", "Copy")}
    out = ["# Ads library", "", f"[Interactive library]({SITE}) · [Study index](README.md)", "",
           f"These {len(ads)} ads appear in the {sum(len(a['rows']) for a in ads)} exercise deliveries: {count['Video']} "
           f"with video, {count['Image']} with an image and {count['Copy']} with copy only. Copy, calls to action and "
           "visuals come from [ads.sqlite](data/ads.sqlite). Different variants can share a visual. The figures describe "
           "the exercise sample, not real brand results.", ""]
    brand = None
    for a in ads:
        if a["brand"] != brand:
            brand = a["brand"]
            out += [f"## {brand}", "", f"[See these ads in the library]({SITE}?brand={brand}) · "
                    f"[Read the study]({a['study']}/CASE_STUDY.md)", ""]
        out += [f"### {a['id']} · {a['format'] if a['media'] else 'Copy only'}", ""]
        if a["format"] == "Image":
            out += [f'<img src="data/{a["media"]}" alt="{a["alt"]}" height="260">', ""]
        elif a["format"] == "Video":
            out += [f"[Watch the video](data/{a['media']})", ""]
        out += ["> " + a["copy"].replace("\n", "  \n> "), "", f"**Call to action:** {a['cta']}", "",
                f"**Decision:** {' '.join(a['read'])}", "",
                "| Market | Platform | Impressions | Clicks | Decision |", "|---|---|---:|---:|---|"]
        out += [f"| {r['region']} | {r['platform']} | {r['impressions']:,} | {r['clicks']:,} | {r['decision']} |"
                for r in a["rows"]] + [""]
    return "\n".join(out)


FILES = {"docs/ads-data.js": script, "ADS.md": markdown}

if __name__ == "__main__":
    ads = library()
    for name, build in FILES.items():
        (ROOT / name).write_text(build(ads), encoding="utf-8", newline="\n")
    print(f"Wrote {len(ads)} ads to {', '.join(FILES)}")
