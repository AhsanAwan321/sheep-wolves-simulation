# Work session 2026-10-28: sheep reproduce

**Date:** 2026-10-28
**Status:** approved 2026-10-28 (the student: "get the last undone task and let's finish that for today")
**Plan:** `docs/superpowers/plans/2026-10-28-work-session.md` (progress is tracked there)
**Carried from:** `docs/superpowers/specs/2026-10-21-work-session-design.md`, item 3

## Goal

Finish the one item left from the 2026-10-21 session: sheep-grass Task 4,
sheep reproduction.

## Items

### 1. Sheep-grass Task 4: sheep reproduce

- **What:** at the end of each step, a sheep that is still alive reproduces
  with probability `reproduce_chance`: its energy is halved and a lamb with
  the other half is placed on the same cell. A sheep that starved this step
  does not reproduce.
- **Source of truth:** the sheep-grass spec and Task 4 of the master plan.
  Working file: `docs/superpowers/plans/2026-10-28-sheep-grass-task-4.md`.
- **Done when:** Task 4's three tests pass (11 sheep tests in all) and
  `scripts/test` gives 48 passed.

### 2. Issue #13: `reproduce_chance` between 0 and 1 (added after the Task 4 review)

- **What:** a test at a chance strictly between 0 and 1, since the existing
  tests only use 0 and 1.
- **How it's shown to work:** red/green, with the chance temporarily used as
  on/off.
- **Done when:** that on/off bug makes a test fail.

### 3. Issue #3: pin Mesa (added 2026-10-28)

- **What:** `mesa>=3.5,<4` → `mesa==3.5.1`; other packages stay unpinned (the
  student's decision).
- **Done when:** CI installs from the file on a fresh machine and passes.

## Out of scope today

- Sheep-grass Tasks 5–6 (the model and the headless run).
- The other open issues (#4, #6, #7, #8, #14). #7 and #14 belong to Task 5.

## Rules

- Tests first, watched failing; `scripts/test` passes before anything is
  marked done.
- Problems found along the way that aren't fixed in the same change are logged
  as issues.
- Push only when the student says so.
