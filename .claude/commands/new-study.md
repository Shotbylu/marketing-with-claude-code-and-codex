---
description: Scaffold a new study folder that follows the existing pattern
argument-hint: <brand> <question>
---

Scaffold a new study for: $ARGUMENTS

The first word is the brand. The rest is the question the study answers.

1. Read `CLAUDE.md`, `portfolio/README.md` and one existing study (`04-starbucks-video-creative-performance-analysis`) for the pattern.
2. Pick the next folder number. Name it `NN-<brand>-<topic>` in lowercase with hyphens.
3. Create `CASE_STUDY.md`, `README.md`, `analysis.py`, `queries.sql` and an empty `outputs/` folder. Copy the structure and headings of study 04. Build `analysis.py` on `portfolio.core.Study` and `portfolio.figures`. Build `queries.sql` on `portfolio/base.sql`.
4. Put the question and the decision it supports at the top of `CASE_STUDY.md`. Leave results, numbers and charts as marked TODO. Do not invent any number.
5. Do not edit `verify.py`, `run_all.py` or `data/`. Tell me if `verify.py` expects exactly ten studies and the new one needs a decision on that.
6. Hand the next step to the `campaign-analyst` agent. Report the files created.
