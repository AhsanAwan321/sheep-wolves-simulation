# Wolves Task 1: `Animal` base class (no behaviour change)

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans for this task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Status:** ✅ done 2026-11-18, commit `9748691`.

**Master plan:** `docs/superpowers/plans/2026-11-18-wolves.md`, Task 1. This file is the working copy of that task. Any change to the steps here is made in the master plan too, in the same commit; tick steps in both. The master plan's progress table is the one that counts.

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

---

### Task 1: `Animal` base class (no behaviour change) ✅

**Files:**
- Modify: `predprey/agents.py` (`Sheep`)
- Test: `tests/test_model.py` (append)

**Interfaces:**
- Produces: `Animal(CellAgent)` with `__init__(model, cell, energy)`, `step() -> None` (move to a random neighbour, `energy -= 1`, `eat()`, remove and return if `energy <= 0`, else with probability `breed_chance()` halve energy and create `type(self)(model, cell, energy)`), and two methods each subclass provides: `eat() -> None`, `breed_chance() -> float`. `Sheep(Animal)`: `eat()` as today; `breed_chance()` returns `model.reproduce_chance`.
- Test helpers in `tests/test_model.py`: `SHEEP_ONLY_RNG42_SHEEP`, `SHEEP_ONLY_RNG42_GRASS` (lists), `table_after(model, steps) -> DataFrame`.

- [x] **Step 1: Write the guard test (it passes now)**

Append to `tests/test_model.py`:
```python
# Recorded 2026-11-18 from the sheep-only model, before wolves existed.
SHEEP_ONLY_RNG42_SHEEP = [98, 101, 97, 93, 89, 95, 88, 85, 82, 78, 76, 71, 67, 66, 62, 60, 60, 59, 58, 60, 62, 61, 62, 61, 60, 59, 60, 57, 55, 58, 55, 61, 62, 59, 61, 60, 57, 61, 63, 64]
SHEEP_ONLY_RNG42_GRASS = [168, 145, 131, 118, 106, 93, 88, 77, 83, 77, 77, 80, 88, 89, 137, 158, 164, 165, 168, 171, 174, 175, 167, 163, 162, 159, 149, 145, 146, 150, 155, 166, 179, 174, 170, 174, 173, 183, 186, 183]


def table_after(model, steps):
    for _ in range(steps):
        model.step()
    return model.datacollector.get_model_vars_dataframe()


def test_sheep_only_run_is_unchanged():
    table = table_after(SheepGrass(rng=42), 40)
    assert table["Sheep"].tolist() == SHEEP_ONLY_RNG42_SHEEP
    assert table["Grass"].tolist() == SHEEP_ONLY_RNG42_GRASS
```
Run: `python -m pytest tests/test_model.py -q`
Expected: 22 passed. This is a refactor guard, not a red test: it must pass before and after.

- [x] **Step 2: Show the guard can fail.** Temporarily change the 0.5 grown-grass chance in `SheepGrass.__init__` to 0.6; the guard must fail. Put it back.

- [x] **Step 3: Move the loop into `Animal`** per the Interfaces block. `Sheep` keeps its docstring's meaning and its `eat()`; the random draws must happen in the same order as today (move, then the breeding draw), or the guard fails.

- [x] **Step 4: Run everything**

Run: `scripts/test`
Expected: 75 passed (all 12 sheep tests unchanged, and the guard).

- [x] **Step 5: Commit** — `Move the sheep's loop into an Animal base class`.
