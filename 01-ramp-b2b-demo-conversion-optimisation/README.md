# Ramp | Which opening line got more qualified companies to a demo?

[Marketing with Claude Code and Codex](../README.md) · Rollout brief

| **Brand** | Ramp |
|---|---|
| **Project** | B2B Demo Conversion Optimisation |
| **Core skill** | A/B testing |
| **One-line result** | The new opener cut cost per qualified attended demo by 56%, even though bookings fell. |

## The assignment

[My original brief](../playbook/README.md#ramp)

> Ramp: read the completed A/B tests, state what changed, what was held fixed, the result, and a ship/kill call.

Codex built the first analysis of the exercise data. Claude Code then audited it, corrected the claims and rewrote the recommendation below.

[**Read the case study**](CASE_STUDY.md) · [Comparison records](outputs/arms.csv) · [Campaign brief](../data/campaign_briefs/ramp.md)

HackerRank exercise · data as of 16 January 2026 · [`case_48`](../data/marketing_requests.csv) · [`case_250`](../data/marketing_requests.csv)

## Try this prompt

Compare the randomised LinkedIn ads for Northeast finance leads. Show bookings, attended demos, cost per attended demo and no-shows. Identify which test isolates the opening line. Tell the copywriter exactly what to keep.

[Files and instructions](../playbook/README.md#ramp) · [Main evidence table](outputs/arms.csv) · [The recommendation](CASE_STUDY.md)

## What the data shows

![Reported cost per attended qualified demo for four randomised arms](outputs/cost.png)

![Reviewed no-shows in each arm against the 20% ceiling](outputs/quality.png)

## Check the analysis

Run `python 01-ramp-b2b-demo-conversion-optimisation/analysis.py` from the [repository root](../README.md#how-to-run). The [Python script](analysis.py) runs the [shared cutoff rules](../portfolio/base.sql) and [project SQL](queries.sql) against read-only copies.

The [delivery ledger](outputs/results.csv) links each result to its source reports. The [spend plan](outputs/plan.csv) separates conditional recommendations from strictly date-confirmed spend. Numeric reports lack explicit settlement dates. [See the reporting convention](../portfolio/README.md). Claude Code's audit notes for this study are in [How Claude Code checked this](CASE_STUDY.md#how-claude-code-checked-this).

[Explore all ten marketing exercises](../README.md#project-index)
