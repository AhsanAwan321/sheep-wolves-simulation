# Wolves Task 2: `Wolf`

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans for this task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Status:** ✅ done 2026-11-18, commit `af27a3a`.

**Master plan:** `docs/superpowers/plans/2026-11-18-wolves.md`, Task 2. This file is the working copy of that task. Any change to the steps here is made in the master plan too, in the same commit; tick steps in both. The master plan's progress table is the one that counts.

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

4. **A wolf landing on a cell with several sheep:** eats exactly one. *(Task 2)*

---

### Task 2: `Wolf` ✅

**Files:**
- Modify: `predprey/agents.py` (add `Wolf`)
- Modify: `tests/conftest.py` (`_make_world` gains `wolf_gain=12`, `wolf_reproduce=0.0`, set as model attributes like the others)
- Test: `tests/test_wolf.py` (create)

**Interfaces:**
- Consumes: `Animal`, `Sheep` (Task 1); `make_world`.
- Produces: `Wolf(Animal)`, `Wolf(model, cell, energy)`. `eat()`: if any `Sheep` are on its cell, remove one chosen with `self.random.choice` and add `model.wolf_gain`. `breed_chance()` returns `model.wolf_reproduce`.

- [x] **Step 1: Write the failing tests**

`tests/test_wolf.py`, with helpers `wolves_in(model)` and `sheep_in(model)` (lists of that type in `model.agents`) and `sheep_on_every_cell_but(model, cell)` (one `Sheep(energy=5)` on every other cell). On the default 3×3 torus every other cell is a neighbour.

| Test | World and action | Assertions |
|---|---|---|
| `test_wolf_only_moves_to_neighbouring_cells` | 6×6, wolf energy 100, 20 steps | each new cell is in the previous cell's `neighborhood.cells` |
| `test_wolf_loses_one_energy_a_step_without_sheep` | wolf energy 5, one step | energy 4 |
| `test_wolf_eats_a_sheep_on_its_new_cell` | `wolf_gain=12`, sheep on every other cell, wolf energy 5, one step | energy 16; 7 sheep left; no sheep on the wolf's cell |
| `test_eaten_sheep_is_gone_from_model_and_cell` | sheep and wolf on one cell, `wolf.eat()` | sheep not in `model.agents`, `sheep.cell is None`, not in the cell's agents |
| `test_wolf_eats_on_the_cell_it_moves_to` | one sheep on the wolf's start cell only, wolf energy 5, one step | energy 4; the sheep is still in `model.agents` |
| `test_wolf_eats_only_one_sheep_when_several_are_there` | 3 sheep on the wolf's cell, `wolf.eat()` | 2 sheep left; energy 17 |
| `test_two_wolves_one_sheep_only_first_eats` | one sheep, two wolves (energy 5) on one cell; `first.eat()`, `second.eat()` | energies `(17, 5)` |
| `test_wolf_that_runs_out_of_energy_is_removed` | wolf energy 1, no sheep, one step | not in `model.agents`; `cell is None` |
| `test_wolf_on_last_energy_that_finds_a_sheep_survives` | sheep on every other cell, wolf energy 1, one step | still in `model.agents`; energy 12 |
| `test_wolf_always_breeds_when_chance_is_one` | `wolf_reproduce=1.0`, energy 10, one step | 2 wolves; cub on the parent's cell; both energies 4.5 |
| `test_wolf_never_breeds_when_chance_is_zero` | `wolf_reproduce=0.0`, energy 10, one step | 1 wolf |
| `test_starving_wolf_does_not_breed` | `wolf_reproduce=1.0`, energy 1, one step | no wolves |
| `test_wolf_reproduce_between_0_and_1_is_used_as_given` | `wolf_reproduce=0.2`; 500 trials of one new wolf (energy 10) stepping once, counting cubs, then removing all wolves | `60 <= cubs <= 140` (as the sheep's issue #13 test) |

- [x] **Step 2: Run them to confirm they fail**

Run: `python -m pytest tests/test_wolf.py -q`
Expected: collection fails with `ImportError: cannot import name 'Wolf'`.

- [x] **Step 3: Add `Wolf`** per the Interfaces block, and the two `make_world` settings.

- [x] **Step 4: Run everything**

Run: `python -m pytest tests/test_wolf.py -q` → 13 passed; `scripts/test` → 88 passed.

- [x] **Step 5: Commit** — `Add Wolf: move, eat a sheep, starve, breed`.
