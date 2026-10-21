# Work session 2026-10-21: close the sheep test gaps, then reproduction

**Date:** 2026-10-21
**Status:** draft, awaiting the student's review
**Plan:** `docs/superpowers/plans/2026-10-21-work-session.md` (progress is tracked there)

## Goal

Today's session has one job: make the sheep and grass tests able to catch the
bugs the 2026-10-18 review found (issues #11 and #12), then add sheep
reproduction (sheep-grass Task 4) on top of tests that can be trusted.

The behaviour of the model does not change for #11 and #12; only the tests
get stronger. Task 4 adds new behaviour, already specified in
`docs/superpowers/specs/2026-09-23-sheep-grass-model-design.md`.

## Items

### 1. Issue #11: a sheep eats on the cell it moves to

- **What:** a test that fails if `Sheep.step()` eats before moving.
- **How it's shown to work:** commit the test with the bug put back (red),
  then restore the code (green).
- **Done when:** the issue's own condition: swapping move and eat makes a test
  in `tests/test_sheep.py` fail.

### 2. Issue #12: `get_eaten()` must reset the countdown

- **What:** today, no test fails if `GrassPatch.get_eaten()` stops setting
  `countdown = regrowth_time`, because `make_world` already starts every patch
  at that value.
- **The test:** take a grown patch, set its `countdown` to a value different
  from `regrowth_time` (for example 99, with `regrowth_time=5`), eat it, and
  check it is still not grown after 4 steps and grown after the 5th.
- **How it's shown to work:** same red/green pattern as #11, with the reset
  line temporarily removed from `get_eaten()`.
- **Done when:** removing the reset from `get_eaten()` makes that test fail.

### 3. Sheep-grass Task 4: sheep reproduce

- **What:** at the end of each step, a living sheep reproduces with
  probability `reproduce_chance`: its energy is halved and a lamb with the
  other half is placed on the same cell. A sheep that starved this step does
  not reproduce.
- **Source of truth:** the sheep-grass spec and Task 4 of the master plan.
  Task 4 gets its own working file,
  `docs/superpowers/plans/2026-10-21-sheep-grass-task-4.md`.
- **Done when:** Task 4's three tests pass and `scripts/test` passes.

## Out of scope today

- Sheep-grass Tasks 5–6 (the model and the headless run).
- The other open issues (#3, #4, #6, #7, #8). #7 belongs to Task 5.

## Rules for every item

- Tests first, watched failing; `scripts/test` passes before anything is
  marked done.
- Close an issue in the commit after its fix (`Issue N: close`).
- Push only when the student says so; never push a deliberately red commit on
  its own.
