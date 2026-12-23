# Marketing with Claude Code and Codex | Paid media dashboard

[Marketing with Claude Code and Codex](../README.md) · Reporting and campaign planning · HackerRank exercises

The question was where the money went and which placements could qualify for another booking. Codex combined ten project exports into one table and built the Looker Studio report. Claude Code later checked that the joins preserve spend and clicks. Start with the figures below or open the report to filter by brand and decision.

[Open the interactive Looker Studio report](https://datastudio.google.com/reporting/4ffd2d75-999a-4e48-9619-33cc135b4428/page/tEnnC) (Google sign-in needed)

<!-- summary:start -->
## Where did the spend go?

The 113 exercise deliveries generated **40,903 clicks** on **$16,749.11 (R292,439)** in spend. Ads that qualified for another booking accounted for **62.1%** of that spend.

| Booking decision | Spend (USD) | Spend (ZAR) | Clicks |
|---|---:|---:|---:|
| clears | $10,401.96 | R181,618 | 23,562 |
| ineligible | $3,870.90 | R67,586 | 11,402 |
| fails | $967.00 | R16,884 | 1,779 |
| pending | $922.35 | R16,104 | 2,078 |
| closed | $320.00 | R5,587 | 524 |
| zero outcomes | $266.90 | R4,660 | 1,558 |

| Brand | Spend (USD) | Spend (ZAR) | Clicks |
|---|---:|---:|---:|
| Target | $6,484.40 | R113,218 | 12,547 |
| Ramp | $1,805.25 | R31,520 | 6,352 |
| LinkedIn | $1,467.60 | R25,624 | 2,939 |
| IKEA | $1,318.00 | R23,012 | 2,614 |
| Fanout | $1,166.64 | R20,370 | 3,682 |
| NVIDIA | $1,148.22 | R20,048 | 5,902 |
| Renault | $1,039.00 | R18,141 | 2,086 |
| Cursor | $1,004.00 | R17,530 | 1,992 |
| Samsung | $992.00 | R17,320 | 2,145 |
| Starbucks | $324.00 | R5,657 | 644 |
<!-- summary:end -->

## Which ads could receive another booking?

In Looker Studio, choose **Starbucks** in the brand filter. The four deliveries cost **$324** and generated **644 clicks**. Set the decision filter to **fails**. The remaining Boston video cost **$72** and received **168 clicks**. It generated first orders for $6 each, but 12% of reviewed customers uninstalled the app against a 10% ceiling. [See the booking decision](../04-starbucks-video-creative-performance-analysis/CASE_STUDY.md).

Reset both filters to see the full exercise sample. The table shows media spend and clicks by brand. The bar chart groups historical spend by the decision on a future booking. The filters apply to both views. Costs in rand use the fixed illustrative conversion below.

| Decision | What the row tells us |
|---|---|
| clears | The placement qualifies for consideration under the worked examples. Another qualifying ad may still win. |
| fails | The reviewed rate breaches the request’s limit. |
| pending | A required report was still open. |
| ineligible | The audience is outside the approved scope. |
| closed | The placement has no spend capacity. |
| zero outcomes | The latest report records no qualifying conversions. |

The dashboard includes 113 exercise deliveries across 14 independent requests. Historical totals describe the sample. The budgets belong to separate briefs, and the different success events cannot be added into a meaningful conversion total. [Read the settlement assumptions](../portfolio/README.md).

## Try this reporting prompt

> Using the attached portfolio_results.csv, group historical spend and clicks by brand, then by booking decision. Reconcile both totals to the file. For Starbucks, explain why the Boston video failed despite its lower order cost. Distinguish eligibility for the next booking from money actually committed.

[Get the reporting file](portfolio_results.csv) · [See the transformation](export.py)

## Source fields

[`portfolio_results.csv`](portfolio_results.csv) puts all ten studies in one table for Looker Studio, Power BI or a spreadsheet. Each row is one ad delivery in one audience, with its spend, clicks, qualifying outcomes, cost per outcome, quality result and planned budget. Money appears in USD, as supplied, and in rand at R17.46 per USD (fixed illustration, rounded for display).

| Column | Meaning |
|---|---|
| `study`, `brand`, `core_skill` | Which of the ten projects the row belongs to |
| `region`, `platform`, `channel`, `audience`, `ad_id` | Where the ad ran and to whom |
| `spend_usd`, `impressions`, `clicks`, `ctr_pct` | Delivery and click-through rate |
| `reported_outcomes`, `cost_per_outcome_usd` | Qualifying outcomes and cost per outcome. Blank means no usable result. |
| `quality_pct`, `quality_limit_pct`, `passes_quality` | The brief's quality check, such as return or failure rate, against its limit |
| `cost_rank`, `decision` | Rank by cost within the audience, and whether the ad clears for the next booking |
| `planned_budget_usd` | Amount in the conditional spend plan. Zero means not funded. |
| `*_zar` | Rand equivalents of the money columns |

## Rebuild

`python run_all.py` regenerates this file after the studies. To rebuild only this table, run `python dashboard/export.py` from the repository root. Then run `python dashboard/ads_library.py`, which writes the [ads library](../ADS.md) and the site’s copy of it from this table and `data/ads.sqlite`.

The live report uses a Google Sheets snapshot of the CSV. Rerunning the local scripts updates the CSV only.

[Back to the portfolio](../README.md)
