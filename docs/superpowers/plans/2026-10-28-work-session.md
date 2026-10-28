# Work Session 2026-10-28 Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to work through this plan item by item. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build sheep-grass Task 4 (sheep reproduce), carried over from the 2026-10-21 session.

**Spec:** `docs/superpowers/specs/2026-10-28-work-session-design.md`

**Starting point:** `91953f5` on `main`, CI green, `scripts/test` 45 passed, 5 open issues.

## Progress

| | Item | Done | Commits |
|---|---|---|---|
| ✅ | 1. Sheep-grass Task 4: sheep reproduce (carried from 2026-10-21) | 2026-10-28 | 2230bcd |
| ✅ | 2. Issue #13: `reproduce_chance` tested between 0 and 1 (added after the Task 4 review) | 2026-10-28 | 1da5825 (red), a1674cc (green), close commit after |
| ✅ | 3. Issue #3: pin Mesa to an exact version (added 2026-10-28) | 2026-10-28 | 4d4098a, close commit after |

**Keeping this up to date:** tick each step as it is finished. When the item's
tests pass and its commits are in, change its row to ✅ with the date and
hashes, in the next commit. Task 4 is also tracked in the master plan and its
working file; update all three together.

---

### Item 1: Sheep-grass Task 4

- [x] **Step 1:** Create `docs/superpowers/plans/2026-10-28-sheep-grass-task-4.md` from the master plan's Task 4, with today's test counts. Corrected the master plan's Step 4 count from 10 to 11 sheep tests.
- [x] **Step 2:** Work Task 4's steps in that file: three tests (1 failing, 2 already passing), then reproduction at the end of `Sheep.step()`. Expected: 11 sheep tests, `scripts/test` 48 passed.
- [x] **Step 3:** Mark Task 4 ✅ in the working file and the master plan, and update the row above.
- [x] **Step 4:** Ask the student before pushing (pushed with issue #13, 2026-10-28).

### Item 2: Issue #13 (added 2026-10-28, after the Task 4 review)

- [x] **Step 1:** Add `test_reproduce_chance_between_0_and_1_is_used_as_given` to `tests/test_sheep.py`: chance 0.2, 500 one-step trials, lambs within 60–140. Passes against the correct code (counts 93–110 over seeds 1–5).
- [x] **Step 2 (red):** Temporarily use the chance as on/off in `Sheep.step()`; only the new test fails (`AssertionError: 500`). The first mutation tried, `1 - chance`, also broke six existing tests, so it was already covered; issue #13's text corrected.
- [x] **Step 3 (green):** Restore `self.random.random() < self.model.reproduce_chance`; `predprey/agents.py` identical to `2230bcd`; `scripts/test` 49 passed.
- [x] **Step 4:** Close #13; master-plan counts for Tasks 5–6 become 57, 60.

Issue #14 (lambs wait a step) stays open for Task 5: it needs `SheepGrass.step()`, which doesn't exist yet.

### Item 3: Issue #3 (added 2026-10-28)

Decision (student, 2026-10-28): pin only Mesa (`mesa==3.5.1`), the dependency
most likely to change under us; `networkx` and `pytest` stay unpinned. Pinning
all 13 installed packages plus a test was judged more than the project needs.
A config change, so no new test: it is checked by installing and running the
suite, locally and in CI.

- [x] **Step 1:** `requirements.txt`: `mesa>=3.5,<4` → `mesa==3.5.1`. Installed Mesa is already 3.5.1, so no rebuild is needed.
- [x] **Step 2:** Local checks: `pip show mesa` 3.5.1; `pip install -r requirements.txt` changes nothing; `scripts/test` 49 passed.
- [x] **Step 3:** Push; CI (fresh install from the file) green on `4d4098a`: installed `mesa-3.5.1`, 49 passed. It also installed newer pandas, numpy, pytest and python-dateutil than the container has (unpinned, as decided); recorded in #3.
- [x] **Step 4:** Close #3.

## End of session (2026-10-28)

All three items done. `scripts/test` 49 passed; 5 open issues. Next session: sheep-grass
Task 5 (the `SheepGrass` model), which should also close issues #7 and #14.
