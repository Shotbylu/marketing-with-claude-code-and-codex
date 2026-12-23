# Marketing with Claude Code and Codex

**How Lungelo Sibisi, a paid advertising specialist, uses AI to decide which ad deserves the next round of budget. Ten brand studies, 34 ads and 113 ad deliveries from the HackerRank marketing dataset.**

[Site](https://shotbylu.github.io/marketing-with-claude-code-and-codex/docs/) · [Ads library](https://shotbylu.github.io/marketing-with-claude-code-and-codex/docs/library.html) · [Playbook](playbook/README.md) · [The kit](#use-the-kit) · [Dataset overview](dashboard/README.md)

## The problem

In 8 of the 20 approved audiences with budget room, the cheapest ad failed its quality limit. The Boston Starbucks video cost $6 per first order, the lowest price, but 12% of those customers uninstalled the app against a 10% limit. Each study sets the quality limit first, then looks for the cheapest ad inside it.

## Ads library

[Open the ads library](https://shotbylu.github.io/marketing-with-claude-code-and-codex/docs/library.html) or [browse all 34 ads on GitHub](ADS.md). Nine ads use a video, 22 use an image and three are copy only. Search by brand, format or result to see each ad’s copy, cost and quality check, and why it was picked or passed over.

## Watch the audit

Three silent, 15-second films show how the exercise data changed a marketing decision. [Play all three on the site](https://shotbylu.github.io/marketing-with-claude-code-and-codex/docs/#films).

| [Starbucks](docs/motion/starbucks.mp4) | [Renault](docs/motion/renault.mp4) | [Fanout](docs/motion/fanout.mp4) |
| --- | --- | --- |
| [![Click timing](docs/motion/starbucks.png)](docs/motion/starbucks.mp4) | [![No-show rates](docs/motion/renault.png)](docs/motion/renault.mp4) | [![Revised cross-posts](docs/motion/fanout.png)](docs/motion/fanout.mp4) |

## What this is

Codex built the original analyses. Claude Code checked the SQL, charts and recommendations against the exercise data. The ten studies show how reporting choices affect marketing decisions.

Claude Code did not write the original analysis code. The lesson is the audit: analysis built by AI needs an independent check before anyone acts on it.

This independent project uses exercise data. The findings do not represent verified company results.

## One second of a Starbucks ad

> **Brief** — Use retention and click data to recommend an opening shot.

In the Seattle exercise, 490 of 1,180 playbacks ended before the three-second mark. The next second, the phone screen showing order-ahead, drew 36 of the 73 in-video CTA clicks. The same delivery logged 193 clicks in all, so the claim is about in-video button clicks, not every click.

![The order-ahead screen drew 36 in-video CTA clicks in one second. The opening three seconds drew 14.](04-starbucks-video-creative-performance-analysis/outputs/clicks.png)

**The next step is an A/B test.** Swap the first second with the phone shot and hold everything else fixed. Keep the new cut only if it lowers the cost of a fulfilled first app order and seven-day uninstalls stay at or below 10%.

[Edit brief](04-starbucks-video-creative-performance-analysis/CASE_STUDY.md) · [Measured intervals](04-starbucks-video-creative-performance-analysis/outputs/moments.csv) · [Short film](docs/motion/starbucks.mp4)

## How Claude Code checked the dataset

One run, planned before any work started. Cheap models did the counting, the strongest model did the judging, and a mid-tier model did the building.

| Step | Model | What it did | What it found |
|---|---|---|---|
| 1. Plan | Plan mode | Wrote the plan, the order of work and which model gets which job, before touching a file. | A plan to approve before any file changed. |
| 2. Inventory | Haiku (subagent) | Checked every local link and listed outdated wording. | No broken local links. |
| 3. Audit | Opus (subagent) | Checked claims against the source tables. | Found duplicate reports and inconsistent denominators. |
| 4. Rebuild | Sonnet (subagents) | Rebuilt the chart system to a [house style](.claude/skills/chart-house-style/SKILL.md), redrew every chart, added a headline claims check to [verify.py](verify.py) and built the kit. | Charts follow one style, with the finding as the title. Every headline number must now trace to a CSV. |
| 5. Front door | Sonnet | Wrote this page, the [playbook](playbook/README.md) and the site. | One front door, one playbook, one site, all from the same audited figures. |
| 6. Consistency sweep | Haiku (subagent) | Made every page agree with the corrected study pages. | Pages that disagreed with the corrected studies were reworded. |
| 7. Final review | Opus (subagent) | Compared each headline with its CSV. | All ten matched. |

Haiku and Opus ran as read-only subagents. Opus is slower and costs more, so it only did the audit and the review, where a missed error is expensive.

### What the audit caught

Six examples show how an audit can change a campaign decision.

- **[Ramp](01-ramp-b2b-demo-conversion-optimisation/CASE_STUDY.md)** — Qualified attendees rose from 44 of 186 bookings to 100 of 145. No-show rates stayed near 19% in both groups. The new opener attracted a better fit.
- **Target's 6% late-delivery check depends on the base.** It divides late orders by units ordered. Divide by net units kept and all four options go over 6%, because between 69% and 76% of ordered units were cancelled or returned. [Target](02-target-apple-product-profitability-analysis/CASE_STUDY.md).
- **Renault's reminder aimed at the wrong cause.** Reviewed no-shows are lower in the West Midlands (5 of 39, 12.8%) than in Greater London (6 of 41, 14.6%), so the lower drive rate is not a no-show problem. [Renault](07-renault-automotive-lead-to-test-drive-analysis/CASE_STUDY.md).
- **Fanout's 212 was never reported.** It is a stacked total. The first snapshot showed 160 first cross-posts and the signed review cut that to 120. [Fanout](09-fanout-marketing-attribution-and-reporting-audit/CASE_STUDY.md).
- **Starbucks' "36 of 73" left out the other clicks.** The 73 are in-video CTA clicks. The delivery logged 193 in all, so the phone shot drew 18.7% of all its clicks. [Starbucks](04-starbucks-video-creative-performance-analysis/CASE_STUDY.md).
- **[Cursor](10-cursor-developer-acquisition-strategy/CASE_STUDY.md)** — Ad 136 already used the suggested line. Four of 21 reviewed submissions failed on the West Coast. Try the line on ad 137 and track failures alongside cost.

## Use the kit

The repo is also a starter project for Claude Code. Everything below is in [`.claude/`](.claude/) or the repo root.

| Piece | What it does |
|---|---|
| [CLAUDE.md](CLAUDE.md) | The ten analyst rules every session reads first: one current report, pending is not a result, quality beats cheap cost. |
| [data-auditor](.claude/agents/data-auditor.md) (Haiku) | Read-only. Traces every number in a study to a CSV row. |
| [campaign-analyst](.claude/agents/campaign-analyst.md) (Sonnet) | Writes the SQL, Python and decision for a study. |
| [decision-reviewer](.claude/agents/decision-reviewer.md) (Opus) | Read-only. Names the assumption that would reverse the recommendation. |
| [chart-house-style](.claude/skills/chart-house-style/SKILL.md) | Headline is the finding, one focus colour, pass and fail in words, a source line. |
| [campaign-audit](.claude/skills/campaign-audit/SKILL.md) | Eleven-step audit of one study against the rules. |
| [ad-test-design](.claude/skills/ad-test-design/SKILL.md) | One variable, one guardrail, a stop rule and a sample check. |
| [client-update](.claude/skills/client-update/SKILL.md) | A short stakeholder update with the decision, limit and next step. |
| [/audit-study](.claude/commands/audit-study.md) | Runs both audit agents, then `verify.py`. Changes no files. |
| [/new-study](.claude/commands/new-study.md) | Scaffolds a study folder from the existing pattern. |
| [/client-update](.claude/commands/client-update.md) | Drafts a client update for the owner to review. |
| [Verify hook](.claude/hooks/verify_after_edit.py) | Runs `verify.py` after edits and shows one pass or fail line. It never blocks. Opening the repo in Claude Code turns it on, and it runs `uv`, which may install the two Python packages. |

**Try it in three steps**

1. Clone the repo: `git clone https://github.com/Shotbylu/marketing-with-claude-code-and-codex`
2. Open the folder in Claude Code.
3. Run `/audit-study 04-starbucks-video-creative-performance-analysis`

Read the [playbook](playbook/README.md) for the prompts and the routing.

## Project index

The ten projects use HackerRank marketing exercises: briefs about real brands with sample data. The recommendations are proposals. No live ads were placed and no budget was spent. Every finding rests on reports without settlement dates, so none is confirmed under the strict rule in [portfolio/README.md](portfolio/README.md).

| # | Brand | Marketing skill | Deliverable | Key finding (undated reports, worked-example view) |
|---|---|---|---|---|
| 01 | [Ramp](01-ramp-b2b-demo-conversion-optimisation/) | A/B testing | [Rollout brief](01-ramp-b2b-demo-conversion-optimisation/CASE_STUDY.md) | The new opener cut cost per qualified attended demo by 56%, even though bookings fell. |
| 02 | [Target](02-target-apple-product-profitability-analysis/) | Commercial analytics | [Product selection](02-target-apple-product-profitability-analysis/CASE_STUDY.md) | AirPods earned $480 (about R8,380) more after ad costs in one comparison, despite selling 48 fewer units. |
| 03 | [Samsung](03-samsung-galaxy-fold8-customer-acquisition/) | Paid media optimisation | [Regional media plan](03-samsung-galaxy-fold8-customer-acquisition/CASE_STUDY.md) | One group-chat ad cleared the 8% return limit in both states. Each cheaper alternative reached 19.05%. |
| 04 | [Starbucks](04-starbucks-video-creative-performance-analysis/) | Creative strategy | [Video edit brief](04-starbucks-video-creative-performance-analysis/CASE_STUDY.md) | Test the order-ahead screen first. It drew 36 of the 73 in-video call-to-action clicks in a single second. |
| 05 | [IKEA](05-ikea-multi-market-campaign-planning/) | Budget allocation | [Budget split](05-ikea-multi-market-campaign-planning/CASE_STUDY.md) | Plan $77 (about R1,340) per approved market and hold $17 (about R300). |
| 06 | [NVIDIA](06-nvidia-b2b-lead-generation-audit/) | Conversion tracking | [Tracking audit](06-nvidia-b2b-lead-generation-audit/CASE_STUDY.md) | One zero followed a completed review. The other still had four days left to run. |
| 07 | [Renault](07-renault-automotive-lead-to-test-drive-analysis/) | Funnel optimisation | [Ad and dealer copy](07-renault-automotive-lead-to-test-drive-analysis/CASE_STUDY.md) | Of 46,376 impressions, 962 led to clicks and 89 to qualifying drives. Test a more specific headline. |
| 08 | [LinkedIn](08-linkedin-user-onboarding-campaign-analysis/) | Growth marketing | [Onboarding copy test](08-linkedin-user-onboarding-campaign-analysis/CASE_STUDY.md) | A first publication cost $5.82 (about R100) in Texas and $8.15 (about R140) in New York. |
| 09 | [Fanout](09-fanout-marketing-attribution-and-reporting-audit/) | Data reconciliation | [Corrected performance report](09-fanout-marketing-attribution-and-reporting-audit/CASE_STUDY.md) | The first snapshot showed 160 first cross-posts. The signed review cut it to 120, and a different ad came out ahead on cost. |
| 10 | [Cursor](10-cursor-developer-acquisition-strategy/) | Performance marketing | [Scaling recommendation](10-cursor-developer-acquisition-strategy/CASE_STUDY.md) | Both cheapest ads failed the quality check. The alternatives can take $152 (about R2,650). |

## All ten in one report

![Portfolio overview: spend and clicks across the 113 exercise deliveries.](dashboard/overview.png)

The [reporting table](dashboard/portfolio_results.csv) joins 113 ad deliveries from the ten studies. Filter to **Starbucks** and then **fails**: the Boston video cost $6 per first order (about R100), but its 12% uninstall rate broke the 10% limit.

[Interactive Looker Studio dashboard](https://datastudio.google.com/reporting/4ffd2d75-999a-4e48-9619-33cc135b4428/page/tEnnC) (Google sign-in needed) · [See results without signing in](dashboard/README.md) · [Export script](dashboard/export.py)

## Data and method

The studies use eight SQLite databases and 14 independent requests. Each request has its own outcome, deadline, quality limit and budget. A result counts as confirmed only when its settlement date is on or before the request's cutoff. The source reports carry no settlement dates for the populated figures, so every plan is conditional. **No proposed spend has dated confirmation.** Dollar figures are USD. Approximate rand figures use a fixed R17.46 per dollar.

[Settlement and attribution rules](portfolio/README.md) · [Shared SQL](portfolio/base.sql) · [Verification checks](verify.py)

## How to run

With [uv](https://github.com/astral-sh/uv) installed, run this from the repository root.

```powershell
uv run --no-project --python 3.12 --with-requirements requirements.txt python run_all.py
```

Or use Python 3.11 or newer in a virtual environment.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe run_all.py
```

On any platform with an active Python environment, run `python run_all.py`. Use `python verify.py` to check existing outputs without redrawing charts. The scripts open the databases read-only, need no accounts and run offline.

## Credits and disclaimer

Independent exercise analysis using Codex and Claude Code. No affiliation with or endorsement by Anthropic or OpenAI.
