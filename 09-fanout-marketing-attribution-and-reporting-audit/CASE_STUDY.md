# Fanout | Did the winning ad survive a reporting audit?

[Marketing with Claude Code and Codex](../README.md) · **Data reconciliation** · HackerRank exercise · data as of 9 April 2026

> **The first snapshot showed 160 first cross-posts. The signed review cut it to 120, and a different ad came out ahead on cost.**

Codex built the first analysis; Claude Code audited the numbers, corrected the claims and redrew the charts.

## Correction for the weekly report

If the first snapshot was ever shared, send this: “The first snapshot included a superseded count. We recorded 120 qualifying first cross-posts on $777.76 in media spend. The top placement delivered 68 at $5.72 each. We’ve updated the recommendation and will reconcile spend to the delivery table before each release.” The data holds no earlier published report, so check what was actually sent before you use it.

## Which figure changed the recommendation

**Choose ad 61 for the US Eastern placement.** The first snapshot made ad 58 look cheaper. A signed review reduced its count from 92 to 52, pushing cost per first cross-post above ad 61. The order of the reports changes the decision.

## Rebuild the count

Case 135 requires one first announcement per eligible workspace, published on both assigned channels. Scheduling alone does not qualify. The analysis restricted the decision to scope 384 and excluded Sydney. Each eligible delivery cost USD 388.88.

| Delivery · ad | Scheduled | First report | Latest report | Cost (USD) | Publication failures |
|---|---:|---:|---:|---:|---:|
| 898 · 58 | 384 | 92 | 52 | 7.48 | 36/384 · 9.38% |
| 899 · 61 | 344 | 68 | 68 | 5.72 | 32/344 · 9.30% |

The [revision history](outputs/revisions.csv) shows `outcome-report_1826` replacing `outcome-report_1823`. The signed review excludes repeated workspace runs and posts missing confirmation from one channel. The first snapshot showed 92 and 68, a total of 160. The signed review cut that to 120, a fall of 25%. Stacking every snapshot would give 212, but nobody reported that figure. It shows what adding old and new reports does. Joining all event rows to spend produces five rows and **USD 1,944.40** for **USD 777.76** of delivery.

## Reporting rule

Start with one row per delivery. Keep the latest visible report for each delivery and event, then do the same for the requested secondary metric. Join those results once. Check that total spend still matches the delivery table before publishing. Keep scheduled announcements and failures in separate columns. The gap between scheduled and qualifying posts includes exclusions beyond recorded failures.

**Attribution and quality.** Both failure rates passed the 12% limit, on 384 and 344 reviewed posts. Subject to settlement, direct the USD 135 budget to ad 61. No pending result can change the cutoff decision. The populated reports lack settlement dates, so the recommendation follows the worked examples and remains conditional.

## How Claude Code checked this

- The audit re-derived the 52, 68 and 92 counts, the $7.48 and $5.72 costs, the 120 total and the $1,944.40 repeated spend. It found no arithmetic mismatch.
- It caught a framing error. 212 was never a reported total: it is a stacked sum. The real correction is 160 to 120, and the correction text no longer assumes an earlier report went out.
- `data-auditor` traces each figure to `outputs/*.csv`. `decision-reviewer` challenges the reporting rule. `/audit-study 09-fanout-marketing-attribution-and-reporting-audit` runs both, then `verify.py`.
- Reuse the [Fanout prompt](../playbook/README.md#fanout).

[Charts](README.md) · [Reconciliation by delivery](outputs/reconciliation.csv) · [Source records](outputs/results.csv) · [Spend plan](outputs/plan.csv) · [SQL](queries.sql)

[See the assignment, prompt and charts](README.md) · [Reuse the workflow](../playbook/README.md#fanout)
