# Marketing with Claude Code and Codex: analyst rules

Use these rules to check the ten HackerRank marketing studies against the exercise dataset.

## Rules

1. Every number traces to a query or a CSV. If you cannot name the file and row, do not print it.
2. One current report per delivery and event. Use the latest visible revision. Never add an
   old and a revised report together (study 09: 92 fell to 52 after review).
3. Pending is not a result. A result is confirmed only when its `settles_on` date is on or
   before the request's `as_of` date. Blank dates stay "undated". Keep the strict view and the
   conditional view in separate columns, as `results.csv` and `plan.csv` do.
4. Quality limits beat cheap cost. If the cheapest option fails the secondary metric limit,
   it is not the pick. Flag it (`cheapest_fails`).
5. No causal claims from timing. A spike next to an edit, launch or date is a hypothesis.
   Say "suggests" and design a test.
6. A measured zero is not an unknown. Zero or missing outcomes have no unit cost.
7. Rand figures use R17.46 per USD and are labelled approximate. Data in the databases is USD.
8. Use only the exercise databases in `data/*.sqlite` and the study folders 01 through 10.
9. Say what the data cannot show. Every recommendation names one limit and one next step.
10. Plain words, short sentences, no hype. Do not claim any vendor made or endorses this repo.

The settlement and attribution detail is in `portfolio/README.md`. Read it before changing
any rule.

## Layout

- `NN-brand-topic/`: `CASE_STUDY.md`, `README.md`, `analysis.py`, `queries.sql`, `outputs/*.csv`, `outputs/*.png`.
- `portfolio/`: shared code. `core.py` (Study class), `figures.py` (charts), `base.sql` (latest-report views).
- `verify.py`: checks tables, plans, source reports and links. `run_all.py`: rebuilds everything.
- `dashboard/export.py`: writes `dashboard/portfolio_results.csv`.
- `dashboard/ads_library.py`: writes `ADS.md` and `docs/ads-data.js` from that table and `data/ads.sqlite`. Do not edit those two by hand.
- `docs/`: the site. `index.html` tells the story, `library.html` is the ads library.
- `data/`: read-only exercise databases. Do not edit.

## How to run

```
uv run --no-project --python 3.12 --with-requirements requirements.txt python run_all.py
uv run --no-project --python 3.12 --with-requirements requirements.txt python verify.py
```

`run_all.py` rebuilds all studies, the dashboard export and the ads library, then runs `verify.py`. Run `verify.py`
alone after a small edit. A failing check means stop and fix, not edit the check.

## Which tool for what

| Need | Use |
|---|---|
| Trace numbers in a study to CSVs, list mismatches | agent `data-auditor` |
| Write SQL and Python for a study and the decision | agent `campaign-analyst` |
| Challenge a recommendation before it ships | agent `decision-reviewer` |
| Step-by-step audit of a study against the rules | skill `campaign-audit` |
| Short stakeholder update from a study | skill `client-update` |
| Design an A/B test (variable, metric, guardrail, stop rule) | skill `ad-test-design` |
| Charts | skill `chart-house-style` |
| New study folder | `/new-study <brand> <question>` |
| Audit a study end to end | `/audit-study <folder>` |
| Update for a stakeholder | `/client-update <folder>` |

## Charts

Follow `.claude/skills/chart-house-style/SKILL.md`: the title is the finding, one focus
colour, pass and fail always with words, a source line on every chart. Draw charts with
`portfolio/figures.py` from the study's CSVs. A chart holds no number its CSV lacks.

## Hook (advisory)

`.claude/hooks/verify_after_edit.py` runs `verify.py` after edits to a study folder,
`README.md`, `dashboard/` or `portfolio/` and prints one pass or fail line. It never blocks.
It is wired in `.claude/settings.json`. It runs `uv`, which may install the two
Python packages on first use.

## Do not

- Commit, push or post anything unless asked.
- Overwrite `outputs/` by hand. Change `analysis.py` or `queries.sql`, then rebuild.
