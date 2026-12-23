# How the marketing data was checked

[Marketing with Claude Code and Codex](../README.md) · [Reporting SQL](base.sql) · [Runner](core.py) · [Checks](../verify.py)

I asked for every recommendation to be traceable to the underlying reports. OpenAI's Codex wrote the original queries and Python scripts in this repository. Claude Code then audited every number and claim against them and rebuilt the charts and checks. This page documents the rules behind the charts, recommendations and dashboard.

**Start with one decision.** In [Fanout](../09-fanout-marketing-attribution-and-reporting-audit/CASE_STUDY.md), the first count of 92 fell to 52 after review. Adding both versions would overstate conversions. Check the [report history](../09-fanout-marketing-attribution-and-reporting-audit/outputs/revisions.csv) against the [final table](../09-fanout-marketing-attribution-and-reporting-audit/outputs/reconciliation.csv) to see which ad won.

## Data and settlement rule

The repository includes eight SQLite databases, 30 [campaign briefs](../data/campaign_briefs/), 500 [requests](../data/marketing_requests.csv), 37 [sample requests](../data/sample_marketing_requests.csv) and the supplied response files. The studies use **14 independent requests**. Each has its own cutoff, success event and budget. Spending proposals are separate scenarios.

**Settlement is the main limitation.** A result is confirmed only if its report was available and its explicit `settles_on` date was on or before the request’s `as_of` date. Later settlements are pending and cannot affect the decision. A missing date leaves settlement unverified. Every populated outcome-stage row and every populated secondary numerator in this snapshot lacks that date. The strict view therefore has no date-confirmed cost per outcome and releases no spend.

The [worked examples](../data/sample_output.csv) treat populated reports with blank dates as usable. The case studies and charts use that **conditional view**. It excludes pending reviews and future reports. Every project keeps the two views separate in `outputs/results.csv` and `outputs/plan.csv`. Require dated confirmation before acting on any proposal.

| Check | How it works |
|---|---|
| Scope | Match request, campaign, brand, scope and ad. Keep ineligible records visible for audit and exclude them from the buy. |
| Attribution | Use the latest visible revision for each delivery and event. Count only the requested qualifying outcome. Keep a measured zero distinct from an unknown result. |
| Unit cost | Divide total spend by total qualifying outcomes for the same cohort. A zero or missing count has no unit cost. Target’s net event already deducts returns and cancellations. |
| Quality | Divide the secondary numerator by its denominator, multiply by 100 and apply the request’s operator and limit before rounding. Flag the cost leader if it fails. |
| Budget | Use the latest published and effective ad limits, remaining capacity, scope ceilings and applicable shared caps. Stop when the authorised room runs out. |
| Video | Among these ten brands, only Starbucks (64 segment rows), Samsung (44) and Cursor (44) have video metrics. Their six MP4s are included, along with the 16 images used by the other ads. Each study uses its own request’s visible intervals. Starbucks labels estimates between boundaries. |

## Trace a decision

Choose a case ID in its project README. The [main](../data/marketing_requests.csv) or [sample](../data/sample_marketing_requests.csv) request gives the budget, success event, quality test and cutoff. The brief supplies the campaign context. Dates belong to the exercise.

1. The runner loads those request rows into an in-memory database and attaches all eight source files read-only. It joins case scopes to delivery and checks both the ad’s campaign and brand.
2. The shared SQL reduces reports to the latest visible version per delivery and event or metric. An open latest review stays open. The runner checks that the selected inputs have exactly one delivery per case scope and ad before calculating individual costs. A different data grain requires aggregation first.
3. The project SQL builds the specific decision tables. The three video cases also use [the segment query](video.sql). Each script writes full evidence, a proposed plan and two PNGs.
4. The [verification script](../verify.py) independently looks up source reports. It uses sample answers only to check the finished plans, never to select placements.

## Delivery ledger

Each `results.csv` preserves the scope, audience, delivery, success event, original report identifiers, publication dates and settlement dates. Results are ranked within scopes. Monetary values are USD, and charts round only for display.

| Columns | Meaning |
|---|---|
| `outcome_status`, `guardrail_status` | Confirmed requires an explicit date at or before cutoff and a usable value. Pending means a future settlement. Undated means published evidence without a settlement date. Unavailable means no usable figure. |
| `confirmed_outcomes`, `confirmed_cpa_usd` | Strict results. A blank denotes missing proof or an undefined ratio. |
| `reported_outcomes`, `cpa_usd`, `guardrail_pct` | Worked-example view, including published numeric values with blank settlement dates. It never imports a future revision. |
| `cost_rank`, `cheapest_fails` | Historical rank before exclusions and a flag when the lowest cost misses the quality rule. |
| `reported_decision` | Initial eligibility, availability and quality decision. Several ads can clear in a scope. The final choice appears in the plan. |

## Budget plans

The plan selects one qualifying ad per scope. Each case funds its best measured options within the available budget. Target’s priced requests use after-media contribution. Its Chicago request compares net units at equal spend. Other projects use cost per qualifying outcome.

- `conditional_usd` uses the reported view. `case_balance_usd` is that request’s balance, repeated for reference on each line. Read it once per request.
- `strict_usd` releases only planned amounts supported by explicitly settled outcome and quality reports. `strict_balance_usd` is the remaining budget. The current snapshot supports no strict releases.
- A scope cap or ad ceiling applies to the next booking. Historical spend is the basis for cost comparisons and is not deducted from that allowance.
- The only positive explicit remaining capacity in the selected records is Boston text in case 01. The analysis treats 12 as outcome slots, consistent with the worked answer. At USD 9 per order, the **estimated** capacity equivalent is USD 108. The USD 55 ad ceiling binds first. A blank capacity adds no separate count limit.
- Shared caps and signed unit terms in requests are applied only to their own briefs. Separate cases cannot be added together to create a larger budget.

## Video and attribution limits

The denominator for retention is the first recorded playback count for that delivery. The numerator is the count at the specified boundary. Video clicks are segment counts, separate from total delivery clicks. The MP4 movie header supplies the file duration. The Starbucks viewing notes come from reviewing the linked file. Interpolation never changes a booking decision.

The databases report cohorts. They do not expose user-level histories for reconstructing every exclusion. The analysis relies on each specified qualifying event and its latest visible revision. A funnel ratio describes progression in the supplied aggregates and cannot establish individual causation.
