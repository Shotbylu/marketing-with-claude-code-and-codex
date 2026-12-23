# Target | Which Apple ad left more money after media costs?

[Marketing with Claude Code and Codex](../README.md) · **Commercial analytics** · HackerRank exercise · data as of 11 and 16 December 2026

> **AirPods earned $480 (about R8,380) more after ad costs in one comparison, despite selling 48 fewer units.**

Codex built the first analysis; Claude Code audited the numbers, corrected the claims and redrew the charts.

## Buyer’s note

Under the $18 Watch margin, select AirPods. At $22 in the other brief, select Watch. Record the margin agreement beside each recommendation. In Chicago, request that agreement before making a profit claim.

## Where the recommendation changes

**The highest measured contribution was USD 4,819.36 for Apple Watch in the Twin Cities Instagram feed**, scope 1379. The same product had the lowest cost per unit in both priced briefs. In scope 1441, however, the AirPods margin outweighed the Watch volume advantage.

## From order lines to contribution

The analysis ranked ads within each scope by media spend divided by net paid, fulfilled Apple units. The event already deducts returns and cancellations. It multiplied those units by the signed contribution in each independent request, then subtracted media spend. Credits were already included.

| Case · scope | Product and ad | Spend (USD) | Units ordered | Net units | Cost/unit | Margin/unit | After media |
|---|---|---:|---:|---:|---:|---:|---:|
| 36 · 1379 | Watch · 09 | 1,340.64 | 1,162 | 280 | 4.79 | 22 | **4,819.36** |
| 36 · 1379 | AirPods · 11 | 1,340.64 | 728 | 224 | 5.99 | 25 | 4,259.36 |
| 532 · 1441 | Watch · 09 | 1,261.56 | 913 | 240 | 5.26 | 18 | 3,058.44 |
| 532 · 1441 | AirPods · 11 | 1,261.56 | 624 | 192 | 6.57 | 25 | **3,538.44** |

All monetary columns are USD. For the next USD 125 block, choose Watch under case 36 terms and AirPods under case 532 terms. In the latter, AirPods contributed **USD 480 more** despite selling 48 fewer units, because each unit carried a $25 margin against $18. These are historical contributions, with no forecast of incremental profit.

**Most ordered units did not survive.** Net units are only 24.1%, 30.8%, 26.3% and 30.8% of units ordered, so between 69% and 76% of ordered units were cancelled or returned. The data does not say why.

## What changes in Chicago?

Case 03 has no signed margins. The Chicago Facebook cost leader, ad 08, cost USD 3.37 per net unit but recorded 4 late orders out of 23. The 6% service limit allows only one. Choose ad 06 at USD 4.27 with 1/24 late. Its USD 73 ceiling leaves USD 112 unused. The Twin Cities Facebook cap was zero.

**Attribution and quality.** The late-delivery report divides by units ordered, not net units. On that base all four priced options pass the 6% limit (3.61% to 3.85%). On net units the late rates would be 15.0%, 12.5%, 13.75% and 12.5%, and every option would exceed 6%. In case 03 the base is close to net units (23 for 19 units), so the briefs are not measured the same way. Confirm the definition with Target before booking. The Chicago pick rests on 23 and 24 reviewed orders. One more late order would fail ad 06 (2/24, 8.3%). Undated numeric reports support the comparison only under the worked examples. Hold spend pending dated confirmation and omit open reviews. The available terms support contribution comparisons only in the two priced scopes.

## How Claude Code checked this

- The audit re-derived all four contributions, the $480 and 48-unit gaps, the R8,380 conversion and the case 03 values. It found no arithmetic mismatch.
- It caught the denominator problem: the 6% pass depends on dividing by units ordered. The table now shows units ordered, and the page says what happens on net units.
- `data-auditor` traces each figure to `outputs/*.csv`. `decision-reviewer` challenges the pick. `/audit-study 02-target-apple-product-profitability-analysis` runs both, then `verify.py`.
- Reuse the [Target prompt](../playbook/README.md#target).

[Charts](README.md) · [Unit economics and placement rankings](outputs/economics.csv) · [Source records](outputs/results.csv) · [Spend plan](outputs/plan.csv) · [SQL](queries.sql)

[See the assignment, prompt and charts](README.md) · [Reuse the workflow](../playbook/README.md#target)
