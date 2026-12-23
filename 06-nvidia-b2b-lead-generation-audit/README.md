# NVIDIA | When does zero mean the campaign failed?

[Marketing with Claude Code and Codex](../README.md) · Tracking audit

| **Brand** | NVIDIA |
|---|---|
| **Project** | B2B Lead Generation Audit |
| **Core skill** | Conversion tracking |
| **One-line result** | One zero followed a completed review. The other still had four days left to run. |

## The assignment

[My original brief](../playbook/README.md#nvidia)

> NVIDIA: audit lead-gen tracking - which outcomes are confirmed vs pending, what is measurable at cutoff, and where tracking gaps hide.

Codex built the first analysis of the exercise data. Claude Code then audited it, corrected the claims and rewrote the recommendation below.

[**Read the case study**](CASE_STUDY.md) · [Review trail](outputs/audit.csv) · [Campaign brief](../data/campaign_briefs/nvidia.md)

HackerRank exercise · data as of 19 August 2026 · [`case_55`](../data/marketing_requests.csv) · [`case_260`](../data/marketing_requests.csv)

## Try this prompt

Compare the two zeroes on the guide download dashboard using only evidence available on 19 August. Trace each from form submission to reviewed delivery. Write the status a campaign manager should see for each.

[Files and instructions](../playbook/README.md#nvidia) · [Main evidence table](outputs/audit.csv) · [The recommendation](CASE_STUDY.md)

## What the data shows

![Two dashboard zeros for ad 46: one confirmed by a completed review, one still awaiting review](outputs/zeros.png)

![Final review versus pending downloads across the two briefs](outputs/downloads.png)

![Form submissions before checking guide delivery](outputs/forms.png)

## Check the analysis

Run `python 06-nvidia-b2b-lead-generation-audit/analysis.py` from the [repository root](../README.md#how-to-run). The [Python script](analysis.py) runs the [shared cutoff rules](../portfolio/base.sql) and [project SQL](queries.sql) against read-only copies.

The [delivery ledger](outputs/results.csv) links each result to its source reports. The [spend plan](outputs/plan.csv) separates conditional recommendations from strictly date-confirmed spend. Numeric reports lack explicit settlement dates. [See the reporting convention](../portfolio/README.md). Claude Code's audit notes for this study are in [How Claude Code checked this](CASE_STUDY.md#how-claude-code-checked-this).

[Explore all ten marketing exercises](../README.md#project-index)
