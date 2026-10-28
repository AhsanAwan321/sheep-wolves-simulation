# Work Session 2026-10-21 Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to work through this plan item by item. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Close issues #11 and #12 (sheep and grass test gaps), then build sheep-grass Task 4 (reproduction).

**Spec:** `docs/superpowers/specs/2026-10-21-work-session-design.md`

**Starting point:** `5ce2fd5` on `main`, CI green, `scripts/test` 44 passed, 6 open issues.

## Progress

| | Item | Done | Commits |
|---|---|---|---|
| ✅ | 1. Issue #11: sheep eats on the cell it moves to | 2026-10-21 | ae89727 (red), 3933b68 (green), 4e32c81 (close) |
| ✅ | 2. Issue #12: `get_eaten()` resets the countdown | 2026-10-21 | a6f8c0e (red), cf13e7b (green), close commit after |
| ➡️ | 3. Sheep-grass Task 4: sheep reproduce | carried to [2026-10-28](2026-10-28-work-session.md) | |

**Keeping this up to date:** tick each step as it is finished. When an item's
tests pass and its commits are in, change its row to ✅ with the date and
hashes, in the next commit. Task 4 is also tracked in the master plan
(`docs/superpowers/plans/2026-09-23-sheep-grass-model.md`) and its own working
file; update all three together.

---

### Item 1: Issue #11 ✅

- [x] **Step 1:** Add `test_sheep_eats_on_the_cell_it_moves_to` to `tests/test_sheep.py`; it passes against the correct code (8 passed).
- [x] **Step 2:** Temporarily make `Sheep.step()` eat before moving; the test fails with `assert 8 == 4`, the other 7 pass. Commit (red): `ae89727`.
- [x] **Step 3:** Restore move-then-eat (`predprey/agents.py` identical to `ff15d83`); `scripts/test` 44 passed. Commit (green): `3933b68`.
- [x] **Step 4:** Close #11; note the added test in the Task 3 plan files; master-plan counts for Tasks 4–6 become 47, 55, 58. Commit: `4e32c81`.
- [x] **Step 5:** Push; CI green on `5ce2fd5`.

### Item 2: Issue #12

**Files:** `tests/test_grass.py` (append); `predprey/agents.py` (temporary change only).

- [x] **Step 1: Write the test**

Append to `tests/test_grass.py`:
```python
def test_eating_resets_a_countdown_that_differs_from_regrowth_time(make_world, grass_on):
    # make_world starts every patch at countdown=regrowth_time, which would
    # hide a get_eaten() that forgot to reset it. Start from 99 instead.
    model = make_world(grown=True, regrowth_time=5)
    grass = grass_on(model.grid.all_cells.cells[0])
    grass.countdown = 99
    grass.get_eaten()
    for _ in range(4):
        grass.step()
    assert grass.fully_grown is False
    grass.step()
    assert grass.fully_grown is True
```
Run: `python -m pytest tests/test_grass.py -q`
Expected: 5 passed (the code is already correct).

- [x] **Step 2: Show it can fail (red commit)**

In `GrassPatch.get_eaten()`, temporarily remove `self.countdown = self.model.regrowth_time`, with a `# TEMPORARY, issue #12` comment.
Run: `python -m pytest tests/test_grass.py -q`
Expected: 1 failed (the new test: still not grown after 5 steps), 4 passed.
Commit: `Issue 12 (red): …`. Do not push.

- [x] **Step 3: Restore the reset (green commit)**

Put the line back; `predprey/agents.py` must match `3933b68`.
Run: `scripts/test`
Expected: 45 passed.
Commit: `Issue 12 (green): …`.

- [x] **Step 4: Close #12**

Set `status: done`, `closed: 2026-10-21`, `commit:` the green hash, with a note naming both commits. Master-plan whole-suite counts for Tasks 4–6 go up by one (48, 56, 59). Commit: `Issue 12: close`.

### Item 3: Sheep-grass Task 4 (carried to `2026-10-28-work-session.md`)

Not started this session. The 2026-10-28 session picks it up, with its working file named `2026-10-28-sheep-grass-task-4.md` instead of the `2026-10-21-…` name below.

- [ ] **Step 1:** Create `docs/superpowers/plans/2026-10-21-sheep-grass-task-4.md` from the master plan's Task 4 (per-task file convention), with the current test counts.
- [ ] **Step 2:** Work Task 4's steps in that file: three failing tests, then reproduction at the end of `Sheep.step()`.
- [ ] **Step 3:** Mark Task 4 ✅ in the working file and the master plan, and update the row above.
- [ ] **Step 4:** Ask the student before pushing.
