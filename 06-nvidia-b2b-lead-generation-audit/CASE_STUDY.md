# NVIDIA | When does zero mean the campaign failed?

[Marketing with Claude Code and Codex](../README.md) · **Conversion tracking** · HackerRank exercise · data as of 19 August 2026

> **One zero followed a completed review. The other still had four days left to run.**

Codex built the first analysis; Claude Code audited the numbers, corrected the claims and redrew the charts.

## Dashboard labels

Use “0 qualifying guide deliveries • review complete” for the reviewed count and “Awaiting review • due 23 August” for the open one. Leave both cost fields blank. A zero denominator and a missing denominator need different explanations.

## What the two reports actually say

**One zero survived reconciliation. The other was a placeholder.** Both dashboards displayed zero for ad 46 on 19 August. Only case 55 had a completed review. Reading both zeroes as failed launches on that display alone would treat an open measurement window as a result. Even the reviewed zero is not a verdict on the ad.

## Follow the event trail

The analysis matched each Northeast delivery to its form submissions, any dashboard display, the signed download event and the separate guide delivery failure report. A qualifying download is the first confirmed guide delivery following an eligible attributed click.

| Case · ad | Forms | Reported downloads | Spend (USD) | USD per download | Delivery failures |
|---|---:|---:|---:|---:|---:|
| 55 · 46 | 725 | 0 final | 266.90 | Undefined | 40/725 · 5.52% |
| 55 · 47 | 565 | 60 | 316.95 | 5.28 | 30/565 · 5.31% |
| 260 · 46 | 290 | Pending | 160.35 | Unknown | 16/290 · 5.52% |
| 260 · 47 | 226 | 36 | 190.41 | 5.29 | 12/226 · 5.31% |

In case 55, review `outcome-report_1660` was due on 18 August. The next day `outcome-report_1661` explicitly recorded a reconciled zero. In case 260, `outcome-report_2082` remained open until 23 August, after the 22 August deadline. Later reports have no part in this decision.

## What to fix

The reviewed zero looks more like a tracking or qualification problem than a failed ad. Case 55 ad 46 had 725 forms and 40 failed deliveries, so about 685 guides were delivered, yet qualifying downloads came to 0. That gap suggests the check to run first. Reconcile eligible click, form and guide delivery IDs before blaming creative. Aggregate reports cannot identify which forms failed qualification or whether tracking dropped a confirmation. Show “pending” until the signed result arrives. For case 55 alone, prepare a guide-preview headline test after verifying the tracking and settlement. Leave the case 260 test on hold.

**Attribution and quality.** All four failure rates clear 8%, which says little about qualification. In each separate USD 120 request, ad 47 has a USD 60 ceiling. Hold the other USD 60 under the worked-example convention. All numeric rows, including the final zero, lack their own settlement date. Strict confirmation therefore remains unavailable.

## How Claude Code checked this

- The audit re-derived the form counts, failure rates, costs per download and review dates (18 and 23 August against the 22 August deadline). It found no arithmetic mismatch.
- It caught a claim this page never makes. An earlier summary line said a zero “justified a pause”, but this page recommends reconciling IDs and holding the test. The supportable line is that only one of the two reviews was complete.
- `data-auditor` traces each figure to `outputs/*.csv`. `decision-reviewer` challenges the status labels. `/audit-study 06-nvidia-b2b-lead-generation-audit` runs both, then `verify.py`.
- Reuse the [NVIDIA prompt](../playbook/README.md#nvidia).

[Charts](README.md) · [Review trail](outputs/audit.csv) · [Source records](outputs/results.csv) · [Spend plan](outputs/plan.csv) · [SQL](queries.sql)

[See the assignment, prompt and charts](README.md) · [Reuse the workflow](../playbook/README.md#nvidia)
