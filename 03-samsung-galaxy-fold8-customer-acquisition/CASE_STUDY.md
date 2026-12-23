# Samsung | Did one Fold8 ad work in both states?

[Marketing with Claude Code and Codex](../README.md) · **Paid media optimisation** · HackerRank exercise · data as of 21 March 2026

> **One group-chat ad cleared the 8% return limit in both states. Each cheaper alternative reached 19.05%.**

Codex built the first analysis; Claude Code audited the numbers, corrected the claims and redrew the charts.

## Media plan

Prepare ad 41, the group-chat video with “Curious what happens to your group chats…”, for both states. Set California to $103 and Texas to $74. If a further dollar becomes available, check Texas first. Its remaining room is $3, while California is full.

## The return check

The cheapest alternatives each returned 4 of 21 reviewed orders, more than double the 8% limit. Ad 41 cleared the limit in both states. Ad 43 uses the same video with different copy (“Switch teams, not group chats…”) and failed in Texas at 19.05%. So the video alone did not carry the result: only ad 41’s copy and video combination passed. A stronger viewing figure alone would have favoured a different ad in Texas.

## What each state would buy

The analysis used the approved switcher households in case 10. A sale counts once per eligible household when its paid, fulfilled order survives the return window. It divided media spend by these retained orders and checked each local return cohort separately.

| State · scope | Ad | Spend (USD) | Kept | USD per order | Returns | Call |
|---|---|---:|---:|---:|---:|---|
| California · 42 | 42 | 52 | 17 | 3.06 | 4/21 · 19.05% | Reject |
| California · 42 | **41** | 64 | 14 | 4.57 | 1/15 · 6.67% | USD 103 |
| Texas · 36 | 43 | 62 | 17 | 3.65 | 4/21 · 19.05% | Reject |
| Texas · 36 | **41** | 64 | 13 | 4.92 | 1/14 · 7.14% | USD 74 |

The proposed split uses USD 177. California is full. Texas has [USD 3 of headroom](outputs/headroom.csv) under a USD 77 ceiling.

## What the video adds

At 4.963 seconds the [group chat video](../data/media/samsung/fold8-keep-group-chats-1127073049896464.mp4) retained 350/606 starts in California (57.76%) and 415/809 in Texas (51.30%) for ad 41. Texas ad 43 retained 56.07% at the same instant but failed on returns. Both ads use this file, so the video does not explain the return gap. The copy or chance on small counts might. Keep the return check ahead of viewing metrics.

The [Quick Share video](../data/media/samsung/fold8-quick-share-2640137879781161.mp4) was measured to 7.799 seconds. Both files run for 15.019 seconds. The [segment records](outputs/segments.csv) cover only part of each film.

**Attribution and quality.** California ad 43 and Texas ad 45 still had pending return reports on 21 March. Neither can change the decision. Published figures lack settlement dates, so the split follows the worked examples and requires dated confirmation.

**Small samples.** The return check rests on 1 of 15 and 1 of 14 reviewed orders for ad 41, against 4 of 21 for the alternatives. One more return would fail ad 41 in both states (Texas 2/14, 14.3%; California 2/15, 13.3%). Apply the rule as the brief sets it, but do not read it as proof that the creatives differ in quality.

## How Claude Code checked this

- The audit re-derived every cost, return rate, retention figure and the USD 177 split. It found no arithmetic mismatch.
- It caught two claims that went too far. “The group chat ad” hid that ad 43 shares the video and failed in Texas, and the thin return cohorts were not stated. Both are now on the page.
- `data-auditor` traces each figure to `outputs/*.csv`. `decision-reviewer` challenges the split. `/audit-study 03-samsung-galaxy-fold8-customer-acquisition` runs both, then `verify.py`.
- Reuse the [Samsung prompt](../playbook/README.md#samsung).

[Charts](README.md) · [Acquisition by market](outputs/acquisition.csv) · [Source records](outputs/results.csv) · [Spend plan](outputs/plan.csv) · [SQL](queries.sql)

[See the assignment, prompt and charts](README.md) · [Reuse the workflow](../playbook/README.md#samsung)
