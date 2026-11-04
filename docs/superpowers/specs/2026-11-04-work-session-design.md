# Work session 2026-11-04: two small decisions, then the SheepGrass model

**Date:** 2026-11-04
**Status:** draft, awaiting the student's review
**Plan:** `docs/superpowers/plans/2026-11-04-work-session.md` (progress is tracked there)
**Previous session:** `2026-10-28-work-session-design.md` (all items done; nothing carried over)

## Goal

Build sheep-grass Task 5, the `SheepGrass` model that runs sheep and grass
together, closing issues #7 and #14 with it. Before that, settle two small
open issues the student asked to include today: #8 and #6. #6 goes first
because it decides what the model does with `regrowth_time=0`.

## Items

### 1. Issue #8: what the Python-version test should require

- **Question:** should `test_python_is_3_12` require exactly 3.12, or 3.12 or
  newer?
- **Recommendation: exactly 3.12** (keep the test). The container and CI both
  pin 3.12 on purpose; the test catches them drifting apart. The reason gets
  written in the test and the issue.
- **Done when:** the decision and its reason are in issue #8, and the test
  matches it.

### 2. Issue #6: what `regrowth_time=0` should mean

- **Question:** eaten grass with `regrowth_time=0` regrows after one step, the
  same as 1; and the planned model crashes when built with 0
  (`randint(1, 0)`).
- **Recommendation: regrowth always takes at least one step,** so 0 is not a
  valid setting. `SheepGrass` rejects `regrowth_time < 1` with a clear
  `ValueError` (a test added to Task 5), and the sheep-grass spec says so.
  The alternative, 0 meaning "grass is never used up", makes a field sheep
  can't run out of, which defeats the model.
- **Done when:** the behaviour is written in the sheep-grass spec and pinned
  by a test.

### 3. Sheep-grass Task 5: the SheepGrass model (closes #7 and #14)

- **What:** `predprey/model.py`: grid, one grass patch per cell, starting
  sheep, `step()` (all sheep in random order, then all grass), and a data
  table of sheep and grown-grass counts per step.
- **Source of truth:** the sheep-grass spec and Task 5 of the master plan.
  Working file: `docs/superpowers/plans/2026-11-04-sheep-grass-task-5.md`.
- **Done when:** Task 5's 10 model tests pass (including the two for #7 and
  #14, plus any added for #6) and `scripts/test` passes.

## Out of scope today

- Sheep-grass Task 6 (headless run).
- Issue #4 (`gh` in the container): needs a rebuild; leave for the end of a
  session.

## Rules

- Tests first, watched failing; `scripts/test` passes before anything is
  marked done.
- Problems found along the way that aren't fixed in the same change are logged
  as issues.
- Push only when the student says so.
