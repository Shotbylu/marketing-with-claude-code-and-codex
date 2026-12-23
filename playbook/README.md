# Claude Code for Marketing: the playbook

[Claude Code for Marketing](../README.md) · [Analysis rules](../portfolio/README.md) · [Dashboard](../dashboard/README.md) · [The kit](../.claude/)

Use these prompts to check the ten HackerRank marketing studies. Codex built the original analyses and Claude Code audited the results.

Not affiliated with or endorsed by Anthropic.

## The seven habits

1. [Brief it with a CLAUDE.md](#1-brief-it-with-rules-in-claudemd)
2. [Plan before it touches a file](#2-plan-first)
3. [Route each job to the right model](#3-route-work-to-subagents-by-model)
4. [Put the house style in a skill](#4-keep-house-style-in-skills)
5. [Let a hook run the checks](#5-let-a-hook-run-the-checks)
6. [Verify every number](#6-verify-every-number)
7. [Make a second agent argue against the answer](#7-make-a-reviewer-argue-against-the-answer)

### 1. Brief it with rules in CLAUDE.md

Claude Code reads `CLAUDE.md` at the start of every session. Put your rules there once, not in every prompt. This repo's [CLAUDE.md](../CLAUDE.md) has ten, for example:

- Every number traces to a query or a CSV. If you cannot name the file and row, do not print it.
- One current report per delivery and event. Never add an old and a revised report together.
- Pending is not a result. Confirmed means settled on or before the cutoff date.
- Quality limits beat cheap cost. If the cheapest option fails the quality limit, it is not the pick.
- No causal claims from timing. Say "suggests" and design a test.
- Do not commit, push or post anything unless asked.

Copy-paste starter for your own project:

> Write a CLAUDE.md for this marketing folder. Rules: every number traces to a file and row; one current report per campaign and date; pending results are not results; a cheaper option that fails the quality limit is not the pick; no causal claims from timing; plain words. Add a table of which agent or command to use for what.

### 2. Plan first

Start in plan mode and review the proposed checks before editing the studies.

> Plan only, no edits. Audit this portfolio, then rebuild what the audit finds. List the steps, which model does each, what each step writes, and how we will know it is done. Show it to me before you start.

Read the plan the way you would read a media plan. Is each job worth its cost? Is there a check at the end?

### 3. Route work to subagents by model

A subagent is a helper with its own instructions and its own context. You pick its model in its file's front matter. Cheap and fast for counting, strongest for judging, in between for building. The routing used on this repo:

| Job | Model | Why |
|---|---|---|
| Count every mention of the version 1 build tool, check every local link | Haiku | Mechanical, no judgement. 92 mentions, 442 links, 0 broken. |
| Audit every number and claim | Opus | Check the source tables before recommending a change. |
| Rebuild charts, add the claims check, build the kit, write the pages | Sonnet | Building work with clear rules. |
| Make every page agree with the corrected studies | Haiku | Mechanical. 31 wording fixes. |
| Final review of the finished repo | Opus | Fresh eyes on everything. It caught a stale PDF and loose wording before publishing. |

The same split sits in the three agents in [`.claude/agents/`](../.claude/agents/): [data-auditor](../.claude/agents/data-auditor.md) on Haiku, [campaign-analyst](../.claude/agents/campaign-analyst.md) on Sonnet and [decision-reviewer](../.claude/agents/decision-reviewer.md) on Opus. The auditor and reviewer are read-only, so they cannot "fix" a number to match the story.

Copy-paste:

> Use the data-auditor agent on 04-starbucks-video-creative-performance-analysis and keep its mismatch table. Then use the decision-reviewer agent on the same folder. Change nothing. Give me both reports and one must-fix list.

Or run the whole thing with one command: `/audit-study 04-starbucks-video-creative-performance-analysis`.

### 4. Keep house style in skills

A skill is a folder with a `SKILL.md` that Claude Code loads when the task matches. Use it for anything you would otherwise repeat in every prompt. [chart-house-style](../.claude/skills/chart-house-style/SKILL.md) makes every chart follow the same rules: the title states the finding, one focus colour, pass and fail always in words, and a source line on every chart. [client-update](../.claude/skills/client-update/SKILL.md) fixes the shape of a stakeholder note, and [ad-test-design](../.claude/skills/ad-test-design/SKILL.md) fixes what a test plan must contain.

> Redraw every chart in this repo to the chart-house-style skill. Draw them from each study's CSVs only. A chart may not hold a number its CSV lacks.

### 5. Let a hook run the checks

A hook is a command Claude Code runs automatically at a point in its work. [verify_after_edit.py](../.claude/hooks/verify_after_edit.py) runs `verify.py` after any edit to a study, the README, the dashboard or the shared code, then prints one pass or fail line. It never blocks, so you see a failure the moment it happens. The wiring is in `.claude/settings.json`.

> Add a PostToolUse hook that runs verify.py after edits to this folder and prints one line. It must never block me.

### 6. Verify every number

This step catches most of what goes wrong. [verify.py](../verify.py) re-reads the source databases independently, rebuilds each result, and checks that every headline number in a callout or the project table is in that study's CSVs or is a plain derivation of them (a difference, a sum, a percent change, or a rand conversion at R17.46). A number that is not in, or simply derived from, the study's CSVs fails the run. It catches unsourced figures and large mismatches, not a number that is off by one.

Run it yourself:

```powershell
uv run --no-project --python 3.12 --with-requirements requirements.txt python verify.py
```

Never edit the check to make it pass. A failure means the text or the data is wrong.

### 7. Make a reviewer argue against the answer

Ask the second agent to look for the way the result could be wrong, not to praise it. [decision-reviewer](../.claude/agents/decision-reviewer.md) answers seven questions: what the decision is, which assumption would reverse it, what is pending, how few events sit under each rate, where the wording overclaims, whether the pick passes the quality limit, and what comparison is missing.

> Which single assumption, if wrong, would reverse your recommendation? Show the rows. Rerun the comparison without that assumption. Tell me how far one more or one fewer event moves each rate.

Examples from the audit of this repo: [Target](../02-target-apple-product-profitability-analysis/CASE_STUDY.md) divides late deliveries by units ordered, not net units. [Fanout](../09-fanout-marketing-attribution-and-reporting-audit/CASE_STUDY.md) shows how adding a superseded report inflates a count. [NVIDIA](../06-nvidia-b2b-lead-generation-audit/CASE_STUDY.md) shows a blank result that looks like a zero.

## Try one in five minutes

1. Open the [Starbucks folder](../04-starbucks-video-creative-performance-analysis/). Open Claude Code in the repo root.
2. Paste the [Starbucks prompt](#starbucks) and point it at `outputs/moments.csv` and `outputs/results.csv`. Ask for a cut list, the calculation and one reason the proposed change could fail.
3. Check the answer against the [measured intervals](../04-starbucks-video-creative-performance-analysis/outputs/moments.csv). The four rows record 14, 36, 15 and 8 clicks. The phone shot received 36 of 73 in-video CTA clicks, or 49.3%. The report cannot tell us whether moving it would improve orders.
4. Run `/audit-study 04-starbucks-video-creative-performance-analysis` and read what the two agents say about your answer.
5. Compare with the [finished brief](../04-starbucks-video-creative-performance-analysis/CASE_STUDY.md). The key test is whether cost per fulfilled first order falls while seven-day uninstalls stay within 10%.

## Setting the brief

Each brief specifies the source data and the rules for the decision.

> Build a single GitHub-ready repository containing 10 paid-media / performance marketing portfolio projects, each based on a real brand in the local "Marketing Dataset".

> Every number in a case study must trace to a query. No invented figures.

Each exercise folder includes its original assignment. The prompts below are shorter versions for reuse.

## Rebuild from source

For a fresh analysis, open Claude Code in this repository, which holds the campaign briefs, requests and SQLite files. For a quick review, attach the linked table and the project's `outputs/results.csv`. The tables are already processed. To test the full workflow independently, withhold the finished outputs.

Use this instruction before the ten exercise prompts.

> Work only from the files provided. Identify the campaign's success event, reporting cutoff and quality limit. Write and run SQL and Python to calculate the result. Keep one current report per delivery and event. Show exclusions, report dates and the calculation behind the recommendation. Separate undated figures from confirmed results. Respect all audience and budget limits. Return a short decision, a useful marketing deliverable and a table I can check. Flag missing evidence and leave unverified spend on hold.

For video reviews, supply the footage and the segment data.

## Prompts by assignment

<a id="ramp"></a>
### Ramp

**Rollout brief** · [Input table](../01-ramp-b2b-demo-conversion-optimisation/outputs/arms.csv) · [See the output](../01-ramp-b2b-demo-conversion-optimisation/CASE_STUDY.md)

[Brief and source files](../01-ramp-b2b-demo-conversion-optimisation/) · [Delivery records](../01-ramp-b2b-demo-conversion-optimisation/outputs/results.csv)

> Compare the randomised LinkedIn ads for Northeast finance leads. Show bookings, qualified attended demos, cost per qualified attended demo and no-shows. Identify which test isolates the opening line. Tell the copywriter exactly what to keep.

<a id="target"></a>
### Target

**Product selection** · [Input table](../02-target-apple-product-profitability-analysis/outputs/economics.csv) · [See the output](../02-target-apple-product-profitability-analysis/CASE_STUDY.md)

[Brief and source files](../02-target-apple-product-profitability-analysis/) · [Delivery records](../02-target-apple-product-profitability-analysis/outputs/results.csv)

> Compare Apple Watch and AirPods within each placement. Use the margin in that request, account for returns exactly once and show which product wins on contribution. State which base the late-delivery rate divides by. What can you decide if the margin is missing?

<a id="samsung"></a>
### Samsung

**Regional media plan** · [Input table](../03-samsung-galaxy-fold8-customer-acquisition/outputs/acquisition.csv) · [See the output](../03-samsung-galaxy-fold8-customer-acquisition/CASE_STUDY.md)

[Brief and source files](../03-samsung-galaxy-fold8-customer-acquisition/) · [Delivery records](../03-samsung-galaxy-fold8-customer-acquisition/outputs/results.csv) · [Segments](../03-samsung-galaxy-fold8-customer-acquisition/outputs/segments.csv)

> Rank switcher ads in California and Texas by cost per retained order. Check local return rates, then compare video retention at matching timestamps. Show how much each state can take, and how many reviewed orders sit under each return rate.

<a id="starbucks"></a>
### Starbucks

**Video edit brief** · [Input table](../04-starbucks-video-creative-performance-analysis/outputs/moments.csv) · [See the output](../04-starbucks-video-creative-performance-analysis/CASE_STUDY.md)

[Brief and source files](../04-starbucks-video-creative-performance-analysis/) · [Delivery records](../04-starbucks-video-creative-performance-analysis/outputs/results.csv)

> Match the Seattle video to its measured intervals. Find where viewers left and where they clicked. Give the editor a precise opening cut, identify the metric that would justify keeping it and check whether Boston should use the same ad. Say what share of the delivery's total clicks the in-video clicks represent.

<a id="ikea"></a>
### IKEA

**Budget split** · [Input table](../05-ikea-multi-market-campaign-planning/outputs/placement_review.csv) · [See the output](../05-ikea-multi-market-campaign-planning/CASE_STUDY.md)

[Brief and source files](../05-ikea-multi-market-campaign-planning/) · [Delivery records](../05-ikea-multi-market-campaign-planning/outputs/results.csv)

> Trace the 30 kit requests on the approval sheet to their delivery and audience. Check eligibility, rejection rates and capacity before splitting the $171 budget between Chicago and New York. Account for every dollar.

<a id="nvidia"></a>
### NVIDIA

**Tracking audit** · [Input table](../06-nvidia-b2b-lead-generation-audit/outputs/audit.csv) · [See the output](../06-nvidia-b2b-lead-generation-audit/CASE_STUDY.md)

[Brief and source files](../06-nvidia-b2b-lead-generation-audit/) · [Delivery records](../06-nvidia-b2b-lead-generation-audit/outputs/results.csv)

> Compare the two zeroes on the guide download dashboard using only evidence available on 19 August. Trace each from form submission to reviewed delivery. Write the status a campaign manager should see for each.

<a id="renault"></a>
### Renault

**Ad and dealer copy** · [Input table](../07-renault-automotive-lead-to-test-drive-analysis/outputs/funnel.csv) · [See the output](../07-renault-automotive-lead-to-test-drive-analysis/CASE_STUDY.md)

[Brief and source files](../07-renault-automotive-lead-to-test-drive-analysis/) · [Delivery records](../07-renault-automotive-lead-to-test-drive-analysis/outputs/results.csv)

> Build the funnel by dealer market from impression to eligible attendance. Identify the stage with the largest drop that a dealer could act on, and check that the proposed fix targets the cause the data shows. Draft a headline and an appointment reminder.

<a id="linkedin"></a>
### LinkedIn

**Onboarding copy test** · [Input table](../08-linkedin-user-onboarding-campaign-analysis/outputs/activation.csv) · [See the output](../08-linkedin-user-onboarding-campaign-analysis/CASE_STUDY.md)

[Brief and source files](../08-linkedin-user-onboarding-campaign-analysis/) · [Delivery records](../08-linkedin-user-onboarding-campaign-analysis/outputs/results.csv) · [Event inventory](../08-linkedin-user-onboarding-campaign-analysis/outputs/event_inventory.csv)

> Check whether the data records an install. Define activation from the available events, compare Texas with New York at equal spend and propose a copy test for the weakest step. Apply the latest effective shared cap.

<a id="fanout"></a>
### Fanout

**Corrected performance report** · [Input table](../09-fanout-marketing-attribution-and-reporting-audit/outputs/reconciliation.csv) · [See the output](../09-fanout-marketing-attribution-and-reporting-audit/CASE_STUDY.md)

[Brief and source files](../09-fanout-marketing-attribution-and-reporting-audit/) · [Delivery records](../09-fanout-marketing-attribution-and-reporting-audit/outputs/results.csv) · [Revisions](../09-fanout-marketing-attribution-and-reporting-audit/outputs/revisions.csv)

> Rebuild first cross-posts using the latest report available per delivery. Compare the result with adding every report. Show the impact on spend and ranking, then draft a correction for stakeholders.

<a id="cursor"></a>
### Cursor

**Scaling recommendation** · [Input table](../10-cursor-developer-acquisition-strategy/outputs/review_cost.csv) · [See the output](../10-cursor-developer-acquisition-strategy/CASE_STUDY.md)

[Brief and source files](../10-cursor-developer-acquisition-strategy/) · [Delivery records](../10-cursor-developer-acquisition-strategy/outputs/results.csv) · [Segments](../10-cursor-developer-acquisition-strategy/outputs/segments.csv)

> Compare cost per first passing review in each region. Reject ads above the starter-test failure limit even if video retention is strong. Return a capped spend plan and one line of copy to test. Check whether any ad already carries that line.

[Return to the portfolio](../README.md)
