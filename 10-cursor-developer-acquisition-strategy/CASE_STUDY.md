# Cursor | Which developer ads can scale without sacrificing quality?

[Marketing with Claude Code and Codex](../README.md) · **Performance marketing** · HackerRank exercise · data as of 21 October 2026

> **Both cheapest ads failed the quality check. The alternatives can take $152 (about R2,650).**

Codex built the first analysis; Claude Code audited the numbers, corrected the claims and redrew the charts.

## Creative test

Add “Run the starter tests before submitting your review” to the approved Northeast ad. Use the existing version as the control. Keep video, audience, button and spend equal. Adopt the line only if cost per qualifying review falls and the failure rate stays within 16%.

This line may not be new. Ad 136 already says “Check that the assigned change passes the exercise tests before submitting your first review.” It failed the starter-test limit at 4/21 on the West Coast, and its Northeast report is still pending. So the line alone may not cut failures. Test it on ad 137’s video and judge it on failure rate as well as cost.

## A plan within the regional limits

**Put USD 81 behind ad 137 in the Northeast and USD 71 behind ad 135 on the West Coast.** Both scopes reach their limits. Hold the remaining USD 36 until new capacity opens. Buying the cheapest review in either region would breach the 16% starter-test failure ceiling.

## What counts as acquisition?

In case 30, an eligible developer has to submit a first review after the assigned change passes the starter tests. The analysis divided delivery spend by those reviews, then checked the reviewed failure cohort in each region. Opening the exercise alone earns no credit.

| Region · ad | Spend (USD) | Reviews | USD each | Failed tests | Decision |
|---|---:|---:|---:|---:|---|
| Northeast · 135 | 66 | 17 | 3.88 | 4/21 · 19.05% | Reject |
| Northeast · **137** | 55 | 14 | 3.93 | 1/15 · 6.67% | Scale |
| West Coast · 136 | 53 | 17 | 3.12 | 4/21 · 19.05% | Reject |
| West Coast · **135** | 58 | 16 | 3.63 | 1/17 · 5.88% | Scale |

## What the video can tell us

On the West Coast, ad 136 held 35.87% of starts to 10.260 seconds in the [demo video](../data/media/cursor/demo-first-review-1533986461599660.mp4), ahead of ad 137 at 23.28% over the same window. It still failed the quality check. Ad 135 retained 523/920 plays (56.85%) to 7.132 seconds in the [other video](../data/media/cursor/review-agent-work-faster-1594766782215046.mp4). The [windows](outputs/segments.csv) end before either film finishes.

**Small samples.** The scale calls rest on 1 of 15 and 1 of 17 reviewed submissions, against 4 of 21 for the rejected ads. One more failure at ad 137 (2/15, 13.3%) would still pass the 16% limit. Two more (3/15, 20%) would not. Apply the rule as set, but do not read it as proof that the ads differ in quality.

**Attribution.** Northeast ad 136 and West Coast ad 138 had pending failure reports. Exclude both. Populated reports lack settlement dates, so the split is conditional on the worked-example convention. Require dated confirmation before scaling.

## How Claude Code checked this

- The audit re-derived every cost per review and ratio, the 81 + 71 split with 36 held, the R2,650 conversion and the retention figures. It found no arithmetic mismatch.
- It caught a gap in the creative test. The proposed starter-test line already runs in ad 136, which failed at 4/21 on the West Coast. The test now says so.
- `data-auditor` traces each figure to `outputs/*.csv`. `decision-reviewer` challenges the scale call. `/audit-study 10-cursor-developer-acquisition-strategy` runs both, then `verify.py`.
- Reuse the [Cursor prompt](../playbook/README.md#cursor).

[Charts](README.md) · [Review costs and retention](outputs/review_cost.csv) · [Source records](outputs/results.csv) · [Spend plan](outputs/plan.csv) · [SQL](queries.sql)

[See the assignment, prompt and charts](README.md) · [Reuse the workflow](../playbook/README.md#cursor)
