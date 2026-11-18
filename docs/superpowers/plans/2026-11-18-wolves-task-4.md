# Wolves Task 4: Measure the cycle, tune `WOLF_RUN` with the student, pin it

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans for this task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Status:** ✅ done 2026-11-18, commit `75c54ea`.

**Master plan:** `docs/superpowers/plans/2026-11-18-wolves.md`, Task 4. This file is the working copy of that task. Any change to the steps here is made in the master plan too, in the same commit; tick steps in both. The master plan's progress table is the one that counts.

**Spec:** `docs/superpowers/specs/2026-11-18-wolves-design.md`

**Session:** `docs/superpowers/plans/2026-11-18-work-session.md`

## Global Constraints

- Python **3.12**, Mesa **3.5.1** (pinned). No new dependencies.
- Randomness only through the model's generator (`self.random` / `agent.random`). Never `import random` in model code.
- **The sheep-only model must not change:** `SheepGrass()` keeps its defaults (20×20, 100 sheep, `grass_energy` 4, `regrowth_time` 15, `reproduce_chance` 0.04) and, with `initial_wolves=0`, gives exactly today's `Sheep` and `Grass` columns for the same seed.
- Existing tests stay as they are. The one allowed edit: `test_data_table_has_one_row_per_step`'s column list becomes `["Sheep", "Wolves", "Grass"]`.
- New `SheepGrass` parameters and defaults: `initial_wolves=0`, `wolves_arrive=50`, `wolf_gain=12`, `wolf_reproduce=0.05`.
- `WOLF_RUN` (starting values; Task 4 may change only the four wolf values): `width=30, height=30, initial_sheep=225, initial_wolves=5, wolves_arrive=50, wolf_gain=12, wolf_reproduce=0.05`.
- Success, per seed over 500 steps: ≥ 2 wolf booms, sheep low after arrival < half the sheep high after arrival, both alive at step 500. At least 15 of seeds 1–20 must pass.
- `scripts/test` stays under about 30 seconds.
- Commit `.claude/project/` and `.cc-history/` with each commit. Push to `main` only when the student says so.

## Review Focus for this task

5. **Boom counting on an empty or all-zero wolf series:** 0 booms, no error. *(Task 4)*

---

### Task 4: Measure the cycle, tune `WOLF_RUN` with the student, pin it ✅

**Files:**
- Create: `predprey/cycle.py`, `tests/test_cycle.py`, `scripts/sweep-wolves`
- Modify: `predprey/model.py` (`WOLF_RUN` values only), `run.py` (`__main__`), `tests/test_run.py`, the wolves spec

**Interfaces:**
- Consumes: `SheepGrass`, `WOLF_RUN`, `run.run(model, steps)`.
- Produces:
  - `count_booms(wolves: Sequence[int]) -> int`, the spec's rule (body below, since the tests don't fully determine it).
  - `passes_cycle_checks(table: DataFrame, wolves_arrive: int, steps: int = 500) -> bool`: `len(table) == steps`, last `Sheep` and last `Wolves` > 0, `count_booms(Wolves) >= 2`, and `min(Sheep[wolves_arrive:]) < max(Sheep[wolves_arrive:]) / 2`.

```python
def count_booms(wolves):
    count, peak, rising, trough = 0, 0, True, 0
    for x in wolves:
        if rising:
            peak = max(peak, x)
            if peak >= 10 and x < peak / 2:
                count += 1
                rising, trough = False, x
        else:
            trough = min(trough, x)
            if x > 2 * trough + 5:
                rising, peak = True, x
    return count
```

- [x] **Step 1: Write the failing measurement tests**

`tests/test_cycle.py`:
- `test_count_booms`, parametrized: `[2, 10, 4, 11, 5]` → 1; `[0, 12, 5, 20, 9]` → 2; `[10, 4, 14, 6]` → 2; `[9, 3, 9, 3]` → 0; `[0, 0, 0]` → 0; `[]` → 0.
- `test_passes_cycle_checks`, parametrized, on hand-made tables (`Grass` all 0), `wolves_arrive=0, steps=6`. With `GOOD_SHEEP = [100, 40, 90, 30, 80, 60]` and `GOOD_WOLVES = [0, 20, 5, 30, 8, 6]`: good → `True`; last wolf 0 → `False`; wolves `[0, 20, 5, 6, 7, 8]` (one boom) → `False`; sheep `[100, 80, 90, 70, 80, 60]` (never below half) → `False`.
- `test_passes_cycle_checks_needs_the_full_run`: the good table with `steps=7` → `False`.

Run: `python -m pytest tests/test_cycle.py -q` → fails (`No module named 'predprey.cycle'`).

- [x] **Step 2: Implement `predprey/cycle.py`.** Run: `python -m pytest tests/test_cycle.py -q` → 11 passed; `scripts/test` → 113 passed. Commit — `Add cycle measurement: count_booms, passes_cycle_checks`.

- [x] **Step 3: Write the sweep script** `scripts/sweep-wolves` (executable, `#!/usr/bin/env python3`, run from the repository root). For every combination of `wolf_gain` in {10, 12, 14, 16}, `wolf_reproduce` in {0.04, 0.05, 0.06}, `initial_wolves` in {5, 10}, with `wolves_arrive` 50 and the rest of `WOLF_RUN`: count passing seeds among 1–20. For the 5 best, also count passes among seeds 21–60 and whether `rng=42` passes. Print a table sorted by passes on 1–20, then 21–60. It takes several minutes; run it in the background. Commit — `Add scripts/sweep-wolves`.

- [x] **Step 4: Run it and stop for the student.** Show the table. Recommend a row that passes at least 15 of seeds 1–20, does about as well on seeds 21–60 (no big drop, which would mean lucky seeds), and passes at `rng=42`. **The student chooses.** If no row passes 15 of seeds 1–20, stop and show the best rows instead (spec: before changing the grid or the success bar).

- [x] **Step 5: Pin the choice (red, then green)**

Append to `tests/test_cycle.py`:
```python
def test_wolf_run_cycles_dramatically_in_most_seeds():
    passing = sum(
        passes_cycle_checks(run(SheepGrass(**WOLF_RUN, rng=seed), 500), WOLF_RUN["wolves_arrive"])
        for seed in range(1, 21)
    )
    assert passing >= 15, passing
```
Append to `tests/test_run.py`:
```python
def test_example_wolf_run_is_a_dramatic_one():
    from predprey.cycle import passes_cycle_checks
    from predprey.model import WOLF_RUN

    table = run(SheepGrass(**WOLF_RUN, rng=42), steps=500)
    assert passes_cycle_checks(table, WOLF_RUN["wolves_arrive"])
```
Run them with the starting `WOLF_RUN`: the `rng=42` test fails (1 boom, as found while planning). Commit (red). *(2026-11-18, as built: the `rng=42` test passed and the 20-seed test failed instead, 10 of 20; `release_wolves()` draws energy before the cell, so the random stream differs from the dry run.)* Then set `WOLF_RUN` to the chosen values; both pass. Change `run.py`'s `__main__` to `run(SheepGrass(**WOLF_RUN, rng=42), steps=500)` and print the last 10 rows.

- [x] **Step 6: Run everything**

Run: `scripts/test` → 115 passed, in under about 30 seconds. `python run.py` prints 10 rows, steps 490–499, with `Sheep`, `Wolves`, `Grass`. Commit (green) — `Tune WOLF_RUN and pin the dramatic cycle`.

- [x] **Step 7: Record it in the spec.** In *The model*'s `WOLF_RUN` table, the chosen values; in *Evidence*, the sweep's numbers for them (seeds 1–20, seeds 21–60, `rng=42`); status `implemented <date>`. Commit, then ask the student before pushing.
