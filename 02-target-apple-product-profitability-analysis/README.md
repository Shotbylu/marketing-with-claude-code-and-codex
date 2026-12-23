# Target | Which Apple ad left more money after media costs?

[Marketing with Claude Code and Codex](../README.md) · Product selection

| **Brand** | Target |
|---|---|
| **Project** | Apple Product Profitability Analysis |
| **Core skill** | Commercial analytics |
| **One-line result** | AirPods earned $480 (about R8,380) more after ad costs in one comparison, despite selling 48 fewer units. |

## The assignment

[My original brief](../playbook/README.md#target)

> Target: rank Apple-unit ads by net cost per fulfilled unit (deduct cancelled/returned), by scope. Find the most profitable placement.

Codex built the first analysis of the exercise data. Claude Code then audited it, corrected the claims and rewrote the recommendation below.

[**Read the case study**](CASE_STUDY.md) · [Unit economics and placement rankings](outputs/economics.csv) · [Campaign brief](../data/campaign_briefs/target.md)

HackerRank exercise · data as of 11 and 16 December 2026 · [`case_03`](../data/sample_marketing_requests.csv) · [`case_36`](../data/marketing_requests.csv) · [`case_532`](../data/marketing_requests.csv)

## Try this prompt

Compare Apple Watch and AirPods within each placement. Use the margin in that request, account for returns exactly once and show which product wins on contribution. What can you decide if the margin is missing?

[Files and instructions](../playbook/README.md#target) · [Main evidence table](outputs/economics.csv) · [The recommendation](CASE_STUDY.md)

## What the data shows

![Media-adjusted contribution by product and commercial brief](outputs/contribution.png)

![Media cost per fulfilled Apple unit after cancellations and returns](outputs/cost.png)

## Check the analysis

Run `python 02-target-apple-product-profitability-analysis/analysis.py` from the [repository root](../README.md#how-to-run). The [Python script](analysis.py) runs the [shared cutoff rules](../portfolio/base.sql) and [project SQL](queries.sql) against read-only copies.

The [delivery ledger](outputs/results.csv) links each result to its source reports. The [spend plan](outputs/plan.csv) separates conditional recommendations from strictly date-confirmed spend. Numeric reports lack explicit settlement dates. [See the reporting convention](../portfolio/README.md). Claude Code's audit notes for this study are in [How Claude Code checked this](CASE_STUDY.md#how-claude-code-checked-this).

[Explore all ten marketing exercises](../README.md#project-index)
