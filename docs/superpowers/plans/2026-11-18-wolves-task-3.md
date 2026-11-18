# Wolves Task 3: Wolves in the model, and `WOLF_RUN`

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans for this task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Status:** ✅ done 2026-11-18, commit `7e8b8a6`.

**Master plan:** `docs/superpowers/plans/2026-11-18-wolves.md`, Task 3. This file is the working copy of that task. Any change to the steps here is made in the master plan too, in the same commit; tick steps in both. The master plan's progress table is the one that counts.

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

1. **Wolf settings given with no wolves** (`initial_wolves=0`, but `wolf_gain=99`, `wolf_reproduce=1.0`, `wolves_arrive=0`): ignored; the sheep-only columns are unchanged. *(Task 3)*
2. **Wolves due after the run ends** (`wolves_arrive=1000`, a 30-step run): no wolves ever appear, no error. *(Task 3)*
3. **`wolves_arrive=0`:** wolves are in row 0 of the table. *(Task 3)*

---

### Task 3: Wolves in the model, and `WOLF_RUN` ✅

**Files:**
- Modify: `predprey/model.py`
- Test: `tests/test_model.py` (append; edit the one column list)

**Interfaces:**
- Consumes: `Wolf`, `Sheep`, `GrassPatch`; `table_after` and the recorded lists (Task 1).
- Produces:
  - `SheepGrass(..., initial_wolves=0, wolves_arrive=50, wolf_gain=12, wolf_reproduce=0.05, rng=None)`, keeping the four as attributes of the same names.
  - Checks before anything is built: `initial_wolves`, `wolves_arrive`, `wolf_gain` pass `operator.index` (else `ValueError: <name> must be an integer, not <value!r>`); then `initial_wolves >= 0`, `wolves_arrive >= 0`, `wolf_gain >= 1` (else `ValueError: <name> must be at least <n>, not <value>`).
  - `release_wolves() -> None`: places `initial_wolves` wolves on random cells (`self.random.choice`), each with energy `self.random.randint(1, 2 * wolf_gain)`.
  - `step()`: if this is step number `wolves_arrive` (the first `step()` call is step 0; keep your own counter), `release_wolves()`; then all sheep `shuffle_do("step")`; then all wolves `shuffle_do("step")`; then grass; then collect; then `running` (still: sheep left).
  - `count_wolves(model) -> int`; data table columns `Sheep`, `Wolves`, `Grass` in that order.
  - `WOLF_RUN`: module-level dict with the values in *Global Constraints*.

- [x] **Step 1: Write the failing tests**

Edit `test_data_table_has_one_row_per_step`: `["Sheep", "Wolves", "Grass"]`. Append (importing `Wolf` and `WOLF_RUN`):

| Test | Setup | Assertions |
|---|---|---|
| `test_wolf_settings_do_nothing_without_wolves` | `SheepGrass(wolves_arrive=0, wolf_gain=99, wolf_reproduce=1.0, rng=42)`, 40 steps | `Sheep`, `Grass` equal the recorded lists; `Wolves` all 0 |
| `test_wolves_arrive_at_the_set_step` | 5×5, `initial_sheep=0, initial_wolves=4, wolves_arrive=3, wolf_gain=50, wolf_reproduce=0.0, rng=1`, 5 steps | `Wolves == [0, 0, 0, 4, 4]` |
| `test_wolves_can_arrive_at_step_zero` | as above with `wolves_arrive=0`, 1 step | `Wolves == [4]` |
| `test_wolves_arriving_after_the_run_ends_never_appear` | `initial_wolves=5, wolves_arrive=1000, rng=1`, 30 steps | `Wolves` all 0 |
| `test_released_wolves_start_with_energy_between_1_and_twice_wolf_gain` | `initial_wolves=50, wolf_gain=3, rng=1`; call `release_wolves()` | 50 wolves; all energies in 1–6; more than one distinct energy |
| `test_sheep_step_before_wolves_within_a_step` | monkeypatch `Sheep.step` and `Wolf.step` to record the class name, then call the original; 5×5, 10 sheep, 5 wolves at step 0, no breeding; one step | some `"Wolf"`; every entry before the first `"Wolf"` is `"Sheep"`, every one from it on is `"Wolf"` |
| `test_cub_does_not_act_in_the_step_it_is_born` | 3×3, `initial_sheep=0, initial_wolves=1, wolves_arrive=0, wolf_gain=50, wolf_reproduce=1.0, rng=1`; one step | 2 wolves with equal energy |
| `test_same_rng_gives_identical_runs_with_wolves` | `SheepGrass(**WOLF_RUN, rng=…)`, 120 steps | rng 1 twice equal; rng 1 and 2 differ; `Wolves` max > 0 |
| `test_wolf_settings_are_checked` (parametrized) | `(wolf_gain, 2.5)`, `(wolf_gain, 0)`, `(initial_wolves, 2.5)`, `(initial_wolves, -1)`, `(wolves_arrive, 2.5)`, `(wolves_arrive, -1)` | `pytest.raises(ValueError, match=setting)` |

- [x] **Step 2: Run them to confirm they fail**

Run: `python -m pytest tests/test_model.py -q`
Expected: collection fails (`cannot import name 'WOLF_RUN'`). With that name present but nothing else, the column test and all 14 new tests fail (the model doesn't accept the wolf settings yet). *(Corrected 2026-11-18: first written as "all but two".)*

- [x] **Step 3: Implement** per the Interfaces block.

- [x] **Step 4: Run everything**

Run: `scripts/test` → 102 passed. Also `python run.py` still prints the sheep-only run (now with a `Wolves` column of 0).

- [x] **Step 5: Commit** — `Add wolves to the model: arrival, step order, Wolves column, WOLF_RUN`.
