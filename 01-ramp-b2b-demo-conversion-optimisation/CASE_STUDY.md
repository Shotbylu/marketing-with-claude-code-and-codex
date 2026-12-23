# Ramp | Which opening line got more qualified companies to a demo?

[Marketing with Claude Code and Codex](../README.md) · **A/B testing** · HackerRank exercise · data as of 16 January 2026

> **The new opener cut cost per qualified attended demo by 56%, even though bookings fell.**

Codex built the first analysis; Claude Code audited the numbers, corrected the claims and redrew the charts.

## Copy brief

Keep “See which team owns a charge before your next AI-spend review.” above the existing body copy and keep “Learn More”. For the next test, hold that opener fixed and change only the button to “See Details”.

## What the controlled test isolated

For Northeast finance leads, keep the new opening once the reports are confirmed. The controlled test generated 100 qualified attended demos against 44 at the same spend. A second comparison changed the button as well, so it cannot tell us whether a new button helped.

## What changed

Both tests randomly split the eligible LinkedIn feed audience. Within each comparison the dates, placement, asset, offer, original body copy and spend were fixed. The analysis counted one qualified, attended Token Spend Management demo per company. A booking alone earned no credit.

| Test and ad | Change | Spend (USD) | Bookings | Qualified and attended | USD per qualified demo | Reviewed no-shows |
|---|---|---:|---:|---:|---:|---:|
| 48 · 54 | Control | 342.36 | 186 | 44 | 7.78 | 33/176 · 18.75% |
| 48 · 160 | Opener | 342.36 | 145 | 100 | 3.42 | 24/125 · 19.20% |
| 250 · 54 | Control | 291.06 | 208 | 33 | 8.82 | 39/208 · 18.75% |
| 250 · 161 | Opener and button | 291.06 | 169 | 75 | 3.88 | 21/110 · 19.09% |

In `ab-test_48` the line “See which team owns a charge before your next AI-spend review.” came before the existing copy. Both arms kept “Learn More”. The treatment generated fewer bookings (145 versus 186) but **56% lower cost per qualified attended demo**. Optimising to bookings would have picked the wrong ad.

**Where the gain came from.** No-show rates were almost the same in both arms (18.75% and 19.20%), so the opener did not improve attendance. It changed who booked. In the control, 44 of 186 bookings (23.7%) became qualified attended demos. With the opener, 100 of 145 (69.0%) did. Read the result as a qualification gain, not an attendance gain.

## Rollout decision

In `ab-test_250` the treatment also replaced “Learn More” with “See Details”. Keep that combination for its own brief and test the button separately before rolling it out. The West Coast scopes were ineligible. The two USD 130 requests are independent.

**Attribution and quality.** All four reviewed no-show rates cleared the 20% maximum. The winning opener was only 0.80 percentage points inside it, and the check rests on 125 reviewed bookings. Two more no-shows (26/125, 20.8%) would breach the limit. Numeric reports have no settlement date, so these are conditional findings under the worked examples. Require dated confirmation before spending and exclude pending reviews.

## How Claude Code checked this

- The audit re-derived the spend, qualified attended counts, costs per demo and no-show ratios and found no mismatch. It did catch the framing: the success event is a qualified attended demo, so “more buyers attended” misread the gain.
- It also flagged the thin margin under the 20% no-show limit, now stated above.
- `data-auditor` traces every figure here to `outputs/*.csv`. `decision-reviewer` argues against the ship call. `/audit-study 01-ramp-b2b-demo-conversion-optimisation` runs both, then `verify.py`.
- Reuse the [Ramp prompt](../playbook/README.md#ramp).

[Charts](README.md) · [Comparison records](outputs/arms.csv) · [Source records](outputs/results.csv) · [Spend plan](outputs/plan.csv) · [SQL](queries.sql)

[See the assignment, prompt and charts](README.md) · [Reuse the workflow](../playbook/README.md#ramp)
