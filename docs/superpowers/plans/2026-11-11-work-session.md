# Work Session 2026-11-11 Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to work through this plan item by item. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Close issue #16 (clear error for non-integer `regrowth_time` / `grass_energy`).

**Spec:** `docs/superpowers/specs/2026-11-11-work-session-design.md`

**Starting point:** `151bacf` on `main`, CI green, `scripts/test` 64 passed, 3 open issues.

## Progress

| | Item | Done | Commits |
|---|---|---|---|
| ✅ | 1. Issue #16: integer settings | 2026-11-11 | 5aba96d (red), 0b05f6b (green), close commit after |
| ✅ | 2. Sheep-grass Task 6: headless run (added 2026-11-11) | 2026-11-11 | d9558ec, db85922 (red), 79a4b32 |

---

### Item 1: Issue #16

**Files:** `docs/superpowers/specs/2026-09-23-sheep-grass-model-design.md`; `tests/test_model.py` (append); `predprey/model.py` (`SheepGrass.__init__`).

Found before starting: today `2.5` and even `3.0` raise `TypeError` from
`randint`; `np.int64` values build. The check must keep the latter.

- [x] **Step 1: Spec.** Add to the sheep-grass spec's parameter notes: `regrowth_time` and `grass_energy` must be integers (counts of steps and energy points); `SheepGrass` raises `ValueError` naming the setting otherwise. Integer-like values such as numpy integers are accepted.
- [x] **Step 2: Tests.** Append to `tests/test_model.py`:
```python
@pytest.mark.parametrize("setting", ["regrowth_time", "grass_energy"])
@pytest.mark.parametrize("value", [2.5, 3.0])
def test_non_integer_settings_are_rejected(setting, value):
    # Issue #16: both are counts. Without a check, randint raises a TypeError
    # that doesn't name the setting.
    with pytest.raises(ValueError, match=setting):
        SheepGrass(**{setting: value}, rng=1)


@pytest.mark.parametrize("setting", ["regrowth_time", "grass_energy"])
def test_numpy_integer_settings_still_build(setting):
    # Issue #16: the check must not reject integer-like values such as numpy's.
    numpy = pytest.importorskip("numpy")
    SheepGrass(**{setting: numpy.int64(4)}, rng=1)
```
Run: `python -m pytest tests/test_model.py -q`
Expected: 4 failed (the rejection tests: `TypeError`, not `ValueError`), 17 passed (15 existing + 2 numpy tests, which already pass). Commit (red). Do not push.
- [x] **Step 3: Check.** In `SheepGrass.__init__`, after `super().__init__(rng=rng)` and before the `regrowth_time < 1` check:
```python
        for name, value in (("regrowth_time", regrowth_time), ("grass_energy", grass_energy)):
            try:
                operator.index(value)
            except TypeError:
                raise ValueError(f"{name} must be an integer, not {value!r}") from None
```
with `import operator` at the top. Run: `python -m pytest tests/test_model.py -q` → 21 passed; `scripts/test` → 70 passed. Commit (green).
- [x] **Step 4: Mutation check.** Result: with `isinstance(value, int)`, exactly the 2 numpy tests fail (19 passed). In a scratch copy, replace `operator.index(value)` with `if not isinstance(value, int): raise TypeError` → the numpy tests fail. Record the result.
- [x] **Step 5: Records.** Close #16. Add a note to Task 5 in the master plan and its working file (6 tests added after the task; whole-suite count for Task 6 becomes 73). Update the row above.

### Item 2: Sheep-grass Task 6 (added 2026-11-11)

- [x] **Step 1:** Create `docs/superpowers/plans/2026-11-11-sheep-grass-task-6.md`; dry-run (3 pass; the check fails when grass is never used up); fix Step 8's CI count (27 → 73).
- [x] **Step 2:** Work Task 6's Steps 1–4 in that file: failing tests (`No module named 'run'`), then `run.py`.
- [x] **Step 3:** Show the student `python run.py` (Step 5) and record their reading in the spec (Step 6).
- [x] **Step 4:** Mark Task 6 ✅ in the working file and the master plan; ask before pushing.

Steps 3 in detail: the student wanted a softer early crash. Three ways to add
grass were compared in a scratch copy over 20 seeds; the student chose
`regrowth_time` 15 (with wolves coming). Red test `db85922`, default change
`79a4b32`; `scripts/test` 74 passed.
