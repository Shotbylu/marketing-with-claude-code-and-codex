# IKEA | Which Chicago audience is actually approved?

[Marketing with Claude Code and Codex](../README.md) · Budget split

| **Brand** | IKEA |
|---|---|
| **Project** | Multi-Market Campaign Planning |
| **Core skill** | Budget allocation |
| **One-line result** | Plan $77 (about R1,340) per approved market and hold $17 (about R300). |

## The assignment

[My original brief](../playbook/README.md#ikea)

> IKEA: allocate a fixed budget across New York and Chicago scopes, respect limits and eligibility, show why a city name alone picks the wrong delivery.

Codex built the first analysis of the exercise data. Claude Code then audited it, corrected the claims and rewrote the recommendation below.

[**Read the case study**](CASE_STUDY.md) · [Audience and eligibility checks](outputs/placement_review.csv) · [Campaign brief](../data/campaign_briefs/ikea.md)

HackerRank exercise · data as of 17 January 2026 · [`case_02`](../data/sample_marketing_requests.csv)

## Try this prompt

Trace the 30 kit requests on the approval sheet to their delivery and audience. Check eligibility, rejection rates and capacity before splitting the $171 budget between Chicago and New York. Account for every dollar.

[Files and instructions](../playbook/README.md#ikea) · [Main evidence table](outputs/placement_review.csv) · [The recommendation](CASE_STUDY.md)

## What the data shows

![Conditional New York and Chicago split and reserve](outputs/budget.png)

![Why Chicago’s highest-volume delivery is ineligible](outputs/eligibility.png)

## Check the analysis

Run `python 05-ikea-multi-market-campaign-planning/analysis.py` from the [repository root](../README.md#how-to-run). The [Python script](analysis.py) runs the [shared cutoff rules](../portfolio/base.sql) and [project SQL](queries.sql) against read-only copies.

The [delivery ledger](outputs/results.csv) links each result to its source reports. The [spend plan](outputs/plan.csv) separates conditional recommendations from strictly date-confirmed spend. Numeric reports lack explicit settlement dates. [See the reporting convention](../portfolio/README.md). Claude Code's audit notes for this study are in [How Claude Code checked this](CASE_STUDY.md#how-claude-code-checked-this).

[Explore all ten marketing exercises](../README.md#project-index)
