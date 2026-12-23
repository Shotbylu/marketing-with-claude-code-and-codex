---
name: client-update
description: Turn one study's outputs into a short stakeholder update with the decision, numbers, limits and next step. Use when asked for a client update, summary email, or status note based on a study folder.
---

# Client update

Write for a busy client or manager. Plain words, short sentences, no hype.

## Steps

1. Read the study's `CASE_STUDY.md`, `outputs/results.csv` and `outputs/plan.csv`.
2. Pick the decision first. If the study has no clear decision, say that and stop.
3. Take every number from a CSV. Use the conditional or strict view and say which. Pending results are written as pending.
4. State the quality limit and whether the pick passes it.
5. Give one limit (what the data cannot show) and one next step with an owner or date if the study has them.
6. Rand figures: R17.46 per USD, labelled approximate.
7. Do not send it. Return the text for the owner to review.

## Template

```
Subject: <Brand>: <decision in six words or fewer>

Decision
<One sentence. What to do, where, with how much.>

The numbers
- <Cost or result>, with the unit and period.
- <Quality check>: <value> against a limit of <limit>. <Passes / Fails>.
- <Budget>: <USD amount> (about R<amount>, approximate at R17.46 per USD).

Limits
- <Pending or undated data, and what it could change.>
- <One thing the data cannot show.>

Next step
<One action, who, by when.>

Source: <study folder>, outputs/<file>.csv
```

Keep it under 150 words. Check each figure once more against the CSV before returning it.
