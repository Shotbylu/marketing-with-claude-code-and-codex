# IKEA | Which Chicago audience is actually approved?

[Marketing with Claude Code and Codex](../README.md) · **Budget allocation** · HackerRank exercise · data as of 17 January 2026

> **Plan $77 (about R1,340) per approved market and hold $17 (about R300).**

Codex built the first analysis; Claude Code audited the numbers, corrected the claims and redrew the charts.

## Approval sheet

Show the city, age band and approval status together. Mark the Chicago 18–24 row “Excluded” even though it appears under the right city. Lock the proposed amount at zero for excluded rows and check the total against the brief.

## Why would a Chicago-only filter waste budget?

**Reserve USD 77 for New York City and USD 77 for Chicago. Leave USD 17 unallocated.** Both approved scopes are full at that point. The biggest Chicago number came from a different audience.

## Trace the copied result

In case 02, the 30 requests on the approval sheet trace to `delivery_20`, ad 03 in `scope_35`. That Chicago audience is labelled 18–24 and explicitly ineligible. Its 7 rejections from 37 reviews also exceeded the 8% ceiling. The approved Chicago audience is `scope_40`, labelled 18+. The eligibility flag decides the booking even where ages overlap.

The analysis counted one eligible kit request per fulfilment confirmation, compared spend per request, then checked the reviewed rejection rate before allocating the USD 171 budget.

| Approved placement | Ad | Spend (USD) | Requests | USD each | Rejections | Plan (USD) |
|---|---|---:|---:|---:|---:|---:|
| New York · 54 | 05 | 52 | 19 | 2.74 | 1/20 · 5% | **77** |
| Chicago · 40 | 05 | 72 | 20 | 3.60 | 5/25 · 20% | 0 |
| Chicago · 40 | 04 | 75 | 19 | 3.95 | 1/20 · 5% | **77** |

## Make the approval sheet safer

Give each row a request ID, scope ID and ad ID. Display the market, age band and eligibility beside them. Block rows marked ineligible before sorting by cost. That prevents a reviewer from selecting a cheaper placement in the wrong group.

**Attribution and limits.** The plan uses the worked examples’ treatment of published numeric reports. Those rows lack explicit settlement dates, so the strict view holds the budget. Reviews due 18 January for New York ad 04 and Chicago ad 02 were pending and cannot affect the 17 January decision. No additional ad ceilings applied to the two selected rows.

**Small samples.** The rejection check rests on 20 reviewed requests for each pick (1 of 20) against 25 for the rejected Chicago ad 05 (5 of 25). One more rejection would put either pick at 2/20, which is 10% and above the 8% limit. Apply the rule as the brief sets it, but treat the ranking of close options as provisional.

## How Claude Code checked this

- The audit re-derived the 30 requests on `delivery_20`, the 7 of 37 rejections, the 77 + 77 split with 17 left, and both rand figures. It found no mismatch.
- The one thing to add was sample size: the pass/fail calls rest on 20 to 25 reviewed requests, now stated above.
- `data-auditor` traces each figure to `outputs/*.csv`. `decision-reviewer` challenges the split. `/audit-study 05-ikea-multi-market-campaign-planning` runs both, then `verify.py`.
- Reuse the [IKEA prompt](../playbook/README.md#ikea).

[Charts](README.md) · [Audience and eligibility checks](outputs/placement_review.csv) · [Source records](outputs/results.csv) · [Spend plan](outputs/plan.csv) · [SQL](queries.sql)

[See the assignment, prompt and charts](README.md) · [Reuse the workflow](../playbook/README.md#ikea)
