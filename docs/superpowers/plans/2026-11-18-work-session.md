# Work Session 2026-11-18 Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to work through this plan item by item. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Write and get approval for the wolves spec.

**Spec:** `docs/superpowers/specs/2026-11-18-work-session-design.md`

**Starting point:** `c139c1f` on `main`, CI green, `scripts/test` 74 passed, 2 open issues; `.gitignore` change uncommitted.

## Progress

| | Item | Done | Commits |
|---|---|---|---|
| ✅ | 1. Wolves spec | 2026-11-18 | 6c55a11 (draft), approval commit after |
| ✅ | 2. Commit the `.superpowers/` ignore line | 2026-11-18 | 6c55a11 |
| ✅ | 3. Wolves implementation plan (added 2026-11-18) | 2026-11-18 | 89c4df6 |
| ✅ | 4. Build the wolves plan (added 2026-11-18; the student chose native) | 2026-11-18 | 9748691 … 75c54ea, review fixes after |

---

### Item 1: Wolves spec

- [x] **Step 1:** Brainstorm with the student (carried on from 2026-11-11): sheep settle first, then wolves; a dramatic cycle; example B chosen from four real runs; 30×30 field with 225 sheep; success = ≥2 wolf booms, sheep swing below half, both alive at step 500, in ≥15 of 20 seeds.
- [x] **Step 2:** Draft `docs/superpowers/specs/2026-11-18-wolves-design.md`.
- [x] **Step 3:** Builder check by a fresh reviewer. It asked (1) whether the spec is approved (answered: the student's review is next) and (2) exactly how a wolf boom is counted. (2) was settled as Claude's call: the experiment's counter, written out with worked examples; the "median 2.25" was really an average and is corrected. Re-checked with that counter: the starting values pass 16 of 20 seeds. Nothing left for the student but approval.
- [x] **Step 4:** Student approves the spec (calls 1–5 approved; existing tests must not be affected, so the model's defaults stay and the wolves get their own settings, `WOLF_RUN`). Commit. The implementation plan (writing-plans) is next.

### Item 2: `.gitignore`

- [x] **Step 1:** Commit `.superpowers/` in `.gitignore` with this session's docs.

### Item 3: Wolves implementation plan (added 2026-11-18)

- [x] **Step 1:** Write `docs/superpowers/plans/2026-11-18-wolves.md` (4 tasks). Dry-run outside the repository: 115 tests, 114 pass with the starting `WOLF_RUN`; the `rng=42` example run has only 1 boom, and the starting values pass 16 of seeds 1–20 but only 24 of seeds 21–60. So Task 4 tunes before pinning, also judges seeds 21–60, and the student picks the values.
- [x] **Step 2:** The student reviews the plan and picks how it is executed: native.

### Item 4: Build the wolves plan (added 2026-11-18)

- [x] Tasks 1–4 of `docs/superpowers/plans/2026-11-18-wolves.md`, each with its working file. The student chose the tuned wolf values (14, 0.06, 5 wolves) from the sweep. `scripts/test` 115 passed.
- [x] Final whole-plan review by a fresh reviewer: no critical findings; one important (the cycle test's margin is smaller than 20/20 suggests), fixed by saying so in the spec and on both tests; three test gaps logged as issues #19–#21. Ask before pushing.
