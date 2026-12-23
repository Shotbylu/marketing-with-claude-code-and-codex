# LinkedIn | Which market got more teams to publish a first campaign?

[Marketing with Claude Code and Codex](../README.md) · **Growth marketing** · HackerRank exercise · data as of 25 August 2026

> **A first publication cost $5.82 (about R100) in Texas and $8.15 (about R140) in New York.**

Codex built the first analysis; Claude Code audited the numbers, corrected the claims and redrew the charts.

## Two versions for New York

**A · Instruction first**  Publish your first sandbox campaign. Practise the steps before you go live.

**B · Benefit first**  Practise the steps before you go live. Publish your first sandbox campaign.

Keep “Try the campaign exercise” on both buttons. Assign eligible teams at random and measure the first verified publication per organisation.

## Why the click leader lost

New York drew 727 more clicks at equal spend, but Texas delivered 36 more first publications. The largest opportunity in New York is helping teams publish the draft they started. Only 20.83% of drafts reached publication, against 35.00% in Texas. The two states differ in audience and ad, so this is a comparison, not a clean test.

## Define activation before comparing costs

The [event inventory](outputs/event_inventory.csv) contains no LinkedIn install event. In case 207, activation is the first verified sandbox campaign published per eligible organisation. The analysis followed impressions, clicks, drafts and publications separately for each scope.

| Measure | Texas · 1394 | New York · 1395 |
|---|---:|---:|
| Ad | 131 | 132 |
| Impressions | 38,708 | 59,586 |
| Clicks | 1,106 | 1,833 |
| Drafts | 360 | 432 |
| Verified publications | **126** | **90** |
| Draft to publication | 35.00% | 20.83% |
| Spend (USD) | 733.80 | 733.80 |
| Cost per activated organisation (USD) | **5.82** | **8.15** |
| Reviewed publication failures | 30/360 · 8.33% | 30/432 · 6.94% |

## Spend and next test

The 24 August shared cap of USD 105 replaced USD 128. Put USD 70 into Texas, its current ad ceiling, then USD 35 into New York, below its USD 50 ceiling. Hold USD 15 of the USD 120 brief. A Texas limit effective on 29 August cannot be used early.

The Texas creative mentions moving from draft to published, but the regions, ads and CTAs differ. Once approved, randomise the order of the draft-to-publish instruction and benefit within New York. Keep the words, CTA, placement and spend constant. Switch if cost per first publication falls and the failure rate stays within 10%.

**Attribution and quality.** Both rates passed. The failure metric has its own reviewed numerator. It cannot be inferred by subtracting publications from drafts. Numeric reports lack settlement dates, so this conditional plan uses the worked examples. Require dated confirmation and exclude pending reports. The delivery and outcome reports date from late January 2026, seven months before the 25 August decision. The failure checks rest on 360 and 432 reviewed drafts.

## How Claude Code checked this

- The audit re-derived every number in the table, the two costs per publication, the USD 128 to USD 105 cap change and the USD 70 and USD 50 ceilings. It found no arithmetic mismatch.
- It caught wording and age. “Finish their first draft” named the wrong step, because the weak step is draft to publication. The late-January report dates are now stated.
- `data-auditor` traces each figure to `outputs/*.csv`. `decision-reviewer` challenges the next test. `/audit-study 08-linkedin-user-onboarding-campaign-analysis` runs both, then `verify.py`.
- Reuse the [LinkedIn prompt](../playbook/README.md#linkedin).

[Charts](README.md) · [Onboarding by state](outputs/activation.csv) · [Source records](outputs/results.csv) · [Spend plan](outputs/plan.csv) · [SQL](queries.sql)

[See the assignment, prompt and charts](README.md) · [Reuse the workflow](../playbook/README.md#linkedin)
