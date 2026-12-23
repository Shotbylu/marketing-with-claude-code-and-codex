# Renault | Where do fleet buyers drop out before a test drive?

[Marketing with Claude Code and Codex](../README.md) · **Funnel optimisation** · HackerRank exercise · data as of 13 April 2026

> **Of 46,376 impressions, 962 led to clicks and 89 to qualifying drives. Test a more specific headline.**

Codex built the first analysis; Claude Code audited the numbers, corrected the claims and redrew the charts.

## Copy for the next test

**Ad headline**  Bring your delivery route to a Kangoo E-Tech test drive.

**Dealer reminder**  Your Kangoo E-Tech test drive is booked for [time] on [date] at [dealer]. We’ve reserved [trim]. Reply to confirm or choose another time.

Send the reminder only after the dealer confirms the vehicle. Test the headline separately so that the two changes can be evaluated independently. The reminder is a general test. The data does not show that no-shows explain the West Midlands gap (see below).

## Two points worth testing

**Start with the ad.** Across the eligible dealer markets, 46,376 impressions yielded 962 clicks. Impression to click lost 97.93% (a click rate of 2.07%), which is normal for paid social. Treat the headline as a test candidate, not a diagnosis.

**Then check lead qualification in the West Midlands.** Its lower booking-to-drive rate is not a no-show problem. Reviewed no-shows were 12.8% in the West Midlands (5 of 39) against 14.6% in Greater London (6 of 41). The gap in drive rates (44 of 162 against 45 of 132) is also within chance at these volumes (a two-proportion test gives p of about 0.2). It points to lead qualification or bookings that were never reviewed. Check qualification before sending reminders.

## Follow the funnel

The analysis summed the historical deliveries in each approved scope, including ads that fail the next booking check. It credited one attended Kangoo E-Tech drive per eligible business and calculated each drop against the preceding stage.

| Market | Impressions | Clicks | Bookings | Attended | Booked to attended |
|---|---:|---:|---:|---:|---:|
| Greater London | 24,107 | 505 | 132 | 45 | 34.09% |
| West Midlands | 22,269 | 457 | 162 | 44 | 27.16% |
| **Combined** | **46,376** | **962** | **294** | **89** | **30.27%** |

The combined loss was 69.44% from click to booking and 69.73% from booking to eligible attendance. The West Midlands produced 30 more bookings than London yet one fewer qualifying drive. Those differences include qualification. Only a subset of appointments received a no-show review: 39 in the West Midlands and 41 in Greater London.

## Conditional spend plan

**Booking and quality.** London ad 80 cost USD 4.50 per drive but missed the 18% no-show ceiling at 4/20. Prefer ad 75 at USD 5.92 with 12/13 reviewed appointments attended. In the Midlands, ad 76 cost USD 3.85 with 13/14 attended. Allocate USD 68 and USD 78 respectively, leaving USD 54. The call rests on 1 of 13 and 1 of 14 reviewed appointments against 4 of 20 for ad 80. A second no-show at ad 75 (2/13, 15.4%) would still pass the 18% limit. A third (3/13, 23.1%) would not.

**Attribution.** Two no-show reports due 14 April were pending at cutoff. The plan excludes them and treats undated numeric reports as published evidence only. Confirm settlement before booking.

## How Claude Code checked this

- The audit re-derived the funnel counts (46,376, 962, 294, 89), the loss rates and the USD 68 + 78 split. It found no arithmetic mismatch.
- It caught two weak claims. The dealer reminder targeted West Midlands attendance, but reviewed no-shows there were lower than in London. And a 97.93% click loss is normal for paid social, so it does not prove the headline is the problem.
- `data-auditor` traces each figure to `outputs/*.csv`. `decision-reviewer` challenges the diagnosis. `/audit-study 07-renault-automotive-lead-to-test-drive-analysis` runs both, then `verify.py`.
- Reuse the [Renault prompt](../playbook/README.md#renault).

[Charts](README.md) · [Regional and combined funnels](outputs/funnel.csv) · [Source records](outputs/results.csv) · [Spend plan](outputs/plan.csv) · [SQL](queries.sql)

[See the assignment, prompt and charts](README.md) · [Reuse the workflow](../playbook/README.md#renault)
