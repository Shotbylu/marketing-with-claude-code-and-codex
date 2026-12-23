# Renault | Where do fleet buyers drop out before a test drive?

[Marketing with Claude Code and Codex](../README.md) · Ad and dealer copy

| **Brand** | Renault |
|---|---|
| **Project** | Automotive Lead-to-Test-Drive Analysis |
| **Core skill** | Funnel optimisation |
| **One-line result** | Of 46,376 impressions, 962 led to clicks and 89 to qualifying drives. Test a more specific headline. |

## The assignment

[My original brief](../playbook/README.md#renault)

> Renault: funnel from impression to click to test-drive outcome, find the biggest drop-off stage and a fix.

Codex built the first analysis of the exercise data. Claude Code then audited it, corrected the claims and rewrote the recommendation below.

[**Read the case study**](CASE_STUDY.md) · [Regional and combined funnels](outputs/funnel.csv) · [Campaign brief](../data/campaign_briefs/renault.md)

HackerRank exercise · data as of 13 April 2026 · [`case_18`](../data/sample_marketing_requests.csv)

## Try this prompt

Build the funnel by dealer market from impression to eligible attendance. Identify the biggest relative loss and a second problem a dealer could act on. Draft a headline and an appointment reminder.

[Files and instructions](../playbook/README.md#renault) · [Main evidence table](outputs/funnel.csv) · [The recommendation](CASE_STUDY.md)

## What the data shows

![46,376 impressions became 962 clicks, 294 bookings and 89 attended test drives](outputs/funnel.png)

![Loss between each pair of funnel stages](outputs/loss.png)

![Reported cost per attended drive and dealer no-show decisions](outputs/cost.png)

## Check the analysis

Run `python 07-renault-automotive-lead-to-test-drive-analysis/analysis.py` from the [repository root](../README.md#how-to-run). The [Python script](analysis.py) runs the [shared cutoff rules](../portfolio/base.sql) and [project SQL](queries.sql) against read-only copies.

The [delivery ledger](outputs/results.csv) links each result to its source reports. The [spend plan](outputs/plan.csv) separates conditional recommendations from strictly date-confirmed spend. Numeric reports lack explicit settlement dates. [See the reporting convention](../portfolio/README.md). Claude Code's audit notes for this study are in [How Claude Code checked this](CASE_STUDY.md#how-claude-code-checked-this).

[Explore all ten marketing exercises](../README.md#project-index)
