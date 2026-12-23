# Fanout | Did the winning ad survive a reporting audit?

[Marketing with Claude Code and Codex](../README.md) · Corrected performance report

| **Brand** | Fanout |
|---|---|
| **Project** | Marketing Attribution and Reporting Audit |
| **Core skill** | Data reconciliation |
| **One-line result** | The first snapshot showed 160 first cross-posts. The signed review cut it to 120, and a different ad came out ahead on cost. |

## The assignment

[My original brief](../playbook/README.md#fanout)

> Fanout: reconcile delivery, outcome, and secondary reports, surface mismatches and double-counting, define a clean reporting method.

Codex built the first analysis of the exercise data. Claude Code then audited it, corrected the claims and rewrote the recommendation below.

[**Read the case study**](CASE_STUDY.md) · [Reconciliation by delivery](outputs/reconciliation.csv) · [Campaign brief](../data/campaign_briefs/fanout.md)

HackerRank exercise · data as of 9 April 2026 · [`case_135`](../data/marketing_requests.csv)

## Try this prompt

Rebuild first cross-posts using the latest report available per delivery. Compare the result with adding every report. Show the impact on spend and ranking, then draft a correction for stakeholders.

[Files and instructions](../playbook/README.md#fanout) · [Main evidence table](outputs/reconciliation.csv) · [The recommendation](CASE_STUDY.md)

## What the data shows

![Ad ranking on the first report versus the latest signed report](outputs/ranking.png)

![First cross-posts before and after removing superseded reports](outputs/outcomes.png)

![Spend repeated by a raw join compared with unique delivery spend](outputs/spend.png)

## Check the analysis

Run `python 09-fanout-marketing-attribution-and-reporting-audit/analysis.py` from the [repository root](../README.md#how-to-run). The [Python script](analysis.py) runs the [shared cutoff rules](../portfolio/base.sql) and [project SQL](queries.sql) against read-only copies.

The [delivery ledger](outputs/results.csv) links each result to its source reports. The [spend plan](outputs/plan.csv) separates conditional recommendations from strictly date-confirmed spend. Numeric reports lack explicit settlement dates. [See the reporting convention](../portfolio/README.md). Claude Code's audit notes for this study are in [How Claude Code checked this](CASE_STUDY.md#how-claude-code-checked-this).

[Explore all ten marketing exercises](../README.md#project-index)
