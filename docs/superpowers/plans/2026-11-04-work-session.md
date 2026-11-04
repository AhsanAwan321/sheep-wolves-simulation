# Work Session 2026-11-04 Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to work through this plan item by item. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Decide issues #8 and #6, then build sheep-grass Task 5 (the `SheepGrass` model), closing #7 and #14.

**Spec:** `docs/superpowers/specs/2026-11-04-work-session-design.md`

**Starting point:** `0778037` on `main`, CI green, `scripts/test` 49 passed, 5 open issues.

## Progress

| | Item | Done | Commits |
|---|---|---|---|
| ✅ | 1. Issue #8: Python-version test (decision: exactly 3.12) | 2026-11-04 | db8b10d (fix), cb39d98 (close) |
| ✅ | 2. Issue #6: `regrowth_time=0` (decision: at least one step) | 2026-11-04 | 0de50ec (decision), 800ab6b (fix) |
| ✅ | 3. Sheep-grass Task 5: the SheepGrass model (closes #6, #7, #14, #15) | 2026-11-04 | d1fb501, 657f35f (red), 800ab6b |
| ✅ | 4. Issue #18: CI actions off Node.js 20 (added 2026-11-04) | 2026-11-04 | 805ff27, close commit after |

**Keeping this up to date:** tick each step as it is finished. When an item's
tests pass and its commits are in, change its row to ✅ with the date and
hashes, in the next commit. Task 5 is also tracked in the master plan and its
working file; update all three together.

---

### Item 1: Issue #8

- [x] **Step 1:** Get the student's decision: **exactly 3.12** ("I don't want newer versions breaking the whole code and tests").
- [x] **Step 2:** If "exactly 3.12": add a comment to `test_python_is_3_12` saying why (container and CI pin 3.12; the test catches drift). If "3.12 or newer": change the assertion to `sys.version_info[:2] >= (3, 12)` and rename the test.
- [x] **Step 3:** `scripts/test` 49 passed; write the decision and reason in issue #8; commit; close #8.

### Item 2: Issue #6

- [x] **Step 1:** Get the student's decision: **(a) at least one step**; the model rejects `regrowth_time < 1`.
- [x] **Step 2:** Write it in the sheep-grass spec's parameter section.
- [x] **Step 3:** Add the matching test to Task 5 (in the master plan and Task 5's working file): for the recommendation, `SheepGrass(regrowth_time=0)` raises `ValueError` mentioning `regrowth_time`, plus the check in `SheepGrass.__init__`. Task 5's counts go up by one.
- [x] **Step 4:** #6 is closed when Task 5's commit lands with that test.

### Item 3: Sheep-grass Task 5

- [x] **Step 1:** Create `docs/superpowers/plans/2026-11-04-sheep-grass-task-5.md`; add the #7 and #14 tests to Task 5 in the master plan (dry-run: all pass; each fails when its rule is broken). Counts: 10 model tests, suite 59; Task 6 suite 62 (11, 60 and 63 after issue #6's test).
- [x] **Step 2:** (2026-11-04, before the model: a fresh review of the planned code found it ready; its gaps became issues #15 and #16. #15's four tests were added to Task 5 at the student's request: 15 model tests, suite 64, Task 6 suite 67.) Work Task 5's steps in that file: failing tests (`No module named 'predprey.model'`), then `predprey/model.py`.
- [x] **Step 3:** Mark Task 5 ✅ in the working file and the master plan; close #7, #14 (and #6); update the row above.
- [ ] **Step 4:** Ask the student before pushing.

### Item 4: Issue #18 (added 2026-11-04, after the push)

The push of `150527e` warned that `actions/checkout@v4` and
`actions/setup-python@v5` run on deprecated Node.js 20. Each action's
`action.yml` was checked: checkout uses node24 from v5, setup-python from v6;
the latest are v7.0.1 and v7.1.0.

- [x] **Step 1:** `.github/workflows/test.yml`: `actions/checkout@v4` → `@v7`, `actions/setup-python@v5` → `@v7`. Nothing else changes.
- [x] **Step 2:** Push; CI green on `805ff27` (64 passed), no Node.js 20 warning in the log.
- [x] **Step 3:** Close #18.
