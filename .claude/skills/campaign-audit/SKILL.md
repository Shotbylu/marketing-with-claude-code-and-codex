---
name: campaign-audit
description: Step-by-step audit of one study folder against this repo's analyst rules. Use when asked to audit, check or sign off a study, or before a study is shared.
---

# Campaign audit

Audit one study folder (`NN-*/`). Report findings; do not fix unless asked.

## Steps

1. **Files.** The folder has `CASE_STUDY.md`, `README.md`, `analysis.py`, `queries.sql`, `outputs/results.csv`, `outputs/plan.csv` and at least two PNGs.
2. **Run checks.** Run `verify.py` with the uv command in `CLAUDE.md`. Record pass or fail and the first failing assertion.
3. **Trace numbers.** Every number in the text must sit in a CSV. Recompute totals and rates from `results.csv` and `plan.csv`. Mark each as match, rounded or mismatch.
4. **One current report.** In `queries.sql`, confirm the latest visible revision is used per delivery and event. No old and revised reports added together.
5. **Pending is not a result.** Confirmed needs a `settles_on` date on or before `as_of`. Check the strict columns (`confirmed_outcomes`, `strict_usd`) and the conditional ones (`reported_outcomes`, `conditional_usd`) are kept apart and labelled in the text.
6. **Quality beats cost.** Find `cheapest_fails`. If the lowest cost fails the limit, the text must not recommend it.
7. **No causal claims.** Search the text for "caused", "because", "drove", "proves", "will". Each needs a test, not a timing.
8. **Currency.** Rand uses R17.46 per USD and is marked approximate. Source data is USD.
9. **Data scope.** Every figure comes from the exercise dataset.
10. **Charts.** Open each PNG. Check against `.claude/skills/chart-house-style/SKILL.md`: title is the finding, source line present, pass and fail in words, no overlap.
11. **Decision.** The text states the recommendation, one limit and one next step.

## Output

A table with one row per step: pass, fail or note, and the evidence (file and row).
Then a short list: must fix, should fix. State the verify result on its own line.
