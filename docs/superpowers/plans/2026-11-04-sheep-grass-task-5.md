# Sheep-Grass Task 5: The SheepGrass model

**Status:** ✅ done 2026-11-04, commit `800ab6b`; `scripts/test` 64 passed. Closed issues #6, #7, #14, #15.

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans (or superpowers:subagent-driven-development) for this task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** `predprey/model.py` with `SheepGrass`: a 20×20 wrapping grid with one grass patch per cell (about half grown), 100 sheep placed at random, and a `step()` that steps every sheep (in random order) and then every grass patch, recording the sheep and grown-grass counts.

**Master plan:** `docs/superpowers/plans/2026-09-23-sheep-grass-model.md`, Task 5. This file is the working copy of that task. Any change to the steps or code here is made in the master plan too, in the same commit; tick steps in both. The master plan's progress table is the one that counts.

**Spec:** `docs/superpowers/specs/2026-09-23-sheep-grass-model-design.md`

**Session:** `docs/superpowers/plans/2026-11-04-work-session.md`

## Where things stand (2026-11-04)

- Tasks 1–4 are done; `scripts/test` gives 49 passed (12 sheep, 5 grass, 3 environment, 29 issue-tracker).
- This task closes issues #7 (sheep before grass) and #14 (lambs wait a step) with the last two tests in Step 1.
- The task's code and tests were dry-run against the current `predprey/agents.py` outside the repository on 2026-11-04: all 10 model tests pass; putting grass before sheep fails only the #7 test; stepping lambs in their birth step fails only the #14 test.
- Issue #6 decided 2026-11-04: regrowth takes at least one step. `SheepGrass` raises `ValueError` for `regrowth_time < 1` (it would otherwise crash in `randint(1, 0)`); Step 1 has the test, Step 3 the check. This task closes #6, #7, #14 and #15.

## Global Constraints

- Python **3.12**, in the container (dev container Feature) and in CI (`actions/setup-python`). Mesa 3.5 requires Python >= 3.12.
- Dependencies: `mesa>=3.5,<4`, `networkx` (Mesa imports it but does not require it) and `pytest`, in `requirements.txt`. No `mesa[rec]`, no visualization.
- Randomness only through the model's generator (`self.random` / `agent.random`), seeded with `rng=<int>`. Never `import random` in model code. Mesa 3.5 deprecates `seed=`; use `rng=`.
- `scripts/test` is the one test command; it must exit non-zero when a test fails.
- Grid: `OrthogonalMooreGrid`, `torus=True`, default capacity (unlimited agents per cell).
- Defaults: 20×20 grid, 100 sheep, `grass_energy=4`, `regrowth_time=30`, `reproduce_chance=0.04`.
- Do not change the three environment invariants (see `.devcontainer/README.md`). Run `bash .devcontainer/verify.sh` after touching `.devcontainer/`.
- Commit `.claude/project/` and `.cc-history/` with each commit. Push to `main` only when the student says so (the plan pushes at the end of Tasks 1 and 6).

## Review Focus for this task

From the master plan's list, the items this task owns:

1. **No sheep at the start** (`initial_sheep=0`): `agents_by_type[Sheep]` does not exist yet and raises `KeyError`. Expected: the model builds, `running` is `False`, and `step()` still works. *(Task 5)*
2. **Every sheep dies mid-run, then the model is stepped again:** expected no crash; `Sheep` column reads 0. *(Task 5)*
3. **`grass_energy=0`:** starting energy is drawn from `[1, 2 * grass_energy]` = `[1, 0]`, which makes `randint` raise. Expected: the model builds, and each sheep starts with energy 1. *(Task 5)*
5. **A grid that isn't square** (`width != height`): expected one grass patch per cell, `width * height` in total. *(Task 5)*

---

### Task 5: The SheepGrass model ✅

**Note (2026-10-28):** issue #13 added a sheep test after Task 4, so the whole-suite counts below are one higher. Open issues #7 (sheep step before grass) and #14 (lambs wait a step) both belong to this task.

**Note (2026-11-04):** the last two tests in Step 1 close #7 and #14 (dry-run outside the repository: each fails when its rule is broken — grass stepped before sheep, or lambs stepped in their birth step — and passes otherwise). Step 4 and 5 counts include them. Issue #6 was decided the same day (regrowth takes at least one step): `test_regrowth_time_below_one_is_rejected` and the check at the top of `SheepGrass.__init__` close it. Issue #15 (from the pre-review) adds the last four tests in Step 1: about half the grass starts grown, staggered countdowns, varied starting energy and cells, and a new random sheep order each step; each fails when its rule is broken (dry-run). Also found: `SheepGrass(regrowth_time=0)` raises `ValueError` in `randint(1, regrowth_time)`; see issue #6, decided before this task.

**Files:**
- Create: `predprey/model.py`
- Test: `tests/test_model.py`

**Interfaces:**
- Consumes: `GrassPatch(model, cell, fully_grown, countdown)`, `Sheep(model, cell, energy)`.
- Produces:
  - `SheepGrass(width=20, height=20, initial_sheep=100, grass_energy=4, regrowth_time=30, reproduce_chance=0.04, rng=None)`, a `mesa.Model`. Attributes `grid`, `grass_energy`, `regrowth_time`, `reproduce_chance`, `datacollector`, `running`. Method `step() -> None`.
  - `count_sheep(model) -> int`, `count_grown_grass(model) -> int`.
  - `model.datacollector.get_model_vars_dataframe()` has columns `Sheep`, `Grass` and one row per `step()` (none at construction).

- [x] **Step 1: Write the failing tests**

`tests/test_model.py`:
```python
import pytest

from predprey.agents import GrassPatch, Sheep
from predprey.model import SheepGrass, count_grown_grass, count_sheep


def test_construction_places_sheep_and_one_grass_per_cell():
    model = SheepGrass(width=5, height=4, initial_sheep=7, rng=1)
    assert count_sheep(model) == 7
    assert len(model.agents_by_type[GrassPatch]) == 20
    for cell in model.grid.all_cells:
        assert sum(isinstance(a, GrassPatch) for a in cell.agents) == 1


def test_starting_energy_is_between_1_and_twice_grass_energy():
    model = SheepGrass(initial_sheep=50, grass_energy=4, rng=1)
    assert all(1 <= s.energy <= 8 for s in model.agents_by_type[Sheep])


def test_zero_grass_energy_still_builds_with_energy_one():
    model = SheepGrass(initial_sheep=10, grass_energy=0, rng=1)
    assert all(s.energy == 1 for s in model.agents_by_type[Sheep])


def test_data_table_has_one_row_per_step():
    model = SheepGrass(rng=1)
    for _ in range(5):
        model.step()
    table = model.datacollector.get_model_vars_dataframe()
    assert len(table) == 5
    assert list(table.columns) == ["Sheep", "Grass"]


def test_grass_column_counts_grown_patches():
    model = SheepGrass(rng=1)
    model.step()
    table = model.datacollector.get_model_vars_dataframe()
    assert table["Grass"].iloc[-1] == count_grown_grass(model)


def test_same_rng_gives_identical_runs():
    def run(rng):
        model = SheepGrass(rng=rng)
        for _ in range(30):
            model.step()
        return model.datacollector.get_model_vars_dataframe()

    assert run(1).equals(run(1))
    assert not run(1).equals(run(2))


def test_no_sheep_at_start_is_not_running_and_can_still_step():
    model = SheepGrass(initial_sheep=0, rng=1)
    assert model.running is False
    model.step()
    assert model.datacollector.get_model_vars_dataframe()["Sheep"].iloc[-1] == 0


def test_model_stops_running_when_all_sheep_die_and_can_still_step():
    # No regrowth within the run and nothing to eat: everyone starves.
    model = SheepGrass(initial_sheep=10, grass_energy=0, reproduce_chance=0.0, rng=1)
    model.step()
    assert count_sheep(model) == 0
    assert model.running is False
    model.step()
    assert model.datacollector.get_model_vars_dataframe()["Sheep"].tolist() == [0, 0]


def test_sheep_step_before_grass_within_a_step():
    # Issue #7. One sheep on a 3x3 world where every patch is bare but due to
    # regrow this step. Sheep first: it finds no grass (energy 10 - 1 = 9),
    # then the grass regrows. Grass first would let it eat (9 + 4 = 13).
    model = SheepGrass(width=3, height=3, initial_sheep=1, grass_energy=4,
                       reproduce_chance=0.0, rng=1)
    for grass in model.agents_by_type[GrassPatch]:
        grass.fully_grown = False
        grass.countdown = 1
    (sheep,) = model.agents_by_type[Sheep]
    sheep.energy = 10
    model.step()
    assert sheep.energy == 9
    assert count_grown_grass(model) == 9


def test_lamb_does_not_act_in_the_step_it_is_born():
    # Issue #14. One sheep that always reproduces, no grass to eat. After one
    # step there are exactly 2 sheep with 4.5 energy each: the lamb did not
    # move, lose energy or reproduce in its birth step.
    model = SheepGrass(width=3, height=3, initial_sheep=1, reproduce_chance=1.0, rng=1)
    for grass in model.agents_by_type[GrassPatch]:
        grass.fully_grown = False
        grass.countdown = 1000
    (sheep,) = model.agents_by_type[Sheep]
    sheep.energy = 10
    model.step()
    flock = list(model.agents_by_type[Sheep])
    assert len(flock) == 2
    assert [s.energy for s in flock] == [4.5, 4.5]


def test_regrowth_time_below_one_is_rejected():
    # Issue #6: regrowth always takes at least one step, so 0 is not a valid
    # setting (it would also crash in randint(1, 0) below).
    with pytest.raises(ValueError, match="regrowth_time"):
        SheepGrass(regrowth_time=0, rng=1)


def test_about_half_the_grass_starts_grown():
    # Issue #15. 400 patches, each grown with chance 0.5.
    model = SheepGrass(rng=1)
    assert 120 <= count_grown_grass(model) <= 280


def test_ungrown_grass_starts_with_staggered_countdowns():
    # Issue #15. So the field doesn't all regrow on the same step.
    model = SheepGrass(regrowth_time=30, rng=1)
    countdowns = [g.countdown for g in model.agents_by_type[GrassPatch] if not g.fully_grown]
    assert all(1 <= c <= 30 for c in countdowns)
    assert len(set(countdowns)) > 1


def test_sheep_start_with_varied_energy_and_places():
    # Issue #15. Energy is drawn at random and sheep go on random cells.
    model = SheepGrass(initial_sheep=50, rng=1)
    flock = list(model.agents_by_type[Sheep])
    assert len({s.energy for s in flock}) > 1
    assert len({s.cell for s in flock}) > 1


def test_sheep_act_in_a_new_random_order_each_step(monkeypatch):
    # Issue #15. Record which sheep steps when, over two model steps, and
    # compare the order of the sheep that took part in both.
    order = []
    original_step = Sheep.step

    def recording_step(self):
        order.append(self.unique_id)
        original_step(self)

    monkeypatch.setattr(Sheep, "step", recording_step)
    model = SheepGrass(initial_sheep=20, reproduce_chance=0.0, rng=1)
    model.step()
    first, order[:] = order[:], []
    model.step()
    second = order
    both = set(first) & set(second)
    assert len(both) > 1
    assert [u for u in first if u in both] != [u for u in second if u in both]
```

- [x] **Step 2: Run the tests to confirm they fail**

Run: `python -m pytest tests/test_model.py -v`
Expected: FAIL with `ModuleNotFoundError: No module named 'predprey.model'`.

- [x] **Step 3: Implement the model**

`predprey/model.py`:
```python
from mesa import Model
from mesa.datacollection import DataCollector
from mesa.discrete_space import OrthogonalMooreGrid

from predprey.agents import GrassPatch, Sheep


def count_sheep(model):
    # agents_by_type has no Sheep entry until the first sheep is created.
    return len(model.agents_by_type.get(Sheep, ()))


def count_grown_grass(model):
    return sum(1 for g in model.agents_by_type.get(GrassPatch, ()) if g.fully_grown)


class SheepGrass(Model):
    """Sheep wander a wrapping grid, eating grass that regrows."""

    def __init__(
        self,
        width=20,
        height=20,
        initial_sheep=100,
        grass_energy=4,
        regrowth_time=30,
        reproduce_chance=0.04,
        rng=None,
    ):
        super().__init__(rng=rng)
        if regrowth_time < 1:
            raise ValueError(f"regrowth_time must be at least 1, not {regrowth_time}")
        self.grass_energy = grass_energy
        self.regrowth_time = regrowth_time
        self.reproduce_chance = reproduce_chance
        self.grid = OrthogonalMooreGrid((width, height), torus=True, random=self.random)

        for cell in self.grid.all_cells:
            if self.random.random() < 0.5:
                GrassPatch(self, cell, fully_grown=True, countdown=regrowth_time)
            else:
                countdown = self.random.randint(1, regrowth_time)
                GrassPatch(self, cell, fully_grown=False, countdown=countdown)

        cells = self.grid.all_cells.cells
        max_energy = max(1, 2 * grass_energy)
        for _ in range(initial_sheep):
            Sheep(self, self.random.choice(cells), energy=self.random.randint(1, max_energy))

        self.datacollector = DataCollector(
            {"Sheep": count_sheep, "Grass": count_grown_grass}
        )
        self.running = count_sheep(self) > 0

    def step(self):
        sheep = self.agents_by_type.get(Sheep)
        if sheep:
            sheep.shuffle_do("step")  # lambs born during this loop wait a step
        self.agents_by_type[GrassPatch].do("step")
        self.datacollector.collect(self)
        self.running = count_sheep(self) > 0
```

- [x] **Step 4: Run the tests to confirm they pass**

Run: `python -m pytest tests/test_model.py -v`
Expected: 15 passed.

If `test_model_stops_running_when_all_sheep_die_and_can_still_step` fails because a sheep survived step 1: with `grass_energy=0` every sheep starts at energy 1 and eating adds 0, so all must die in step 1. A survivor means the order in `Sheep.step` is wrong. Debug that; do not loosen the test.

- [x] **Step 5: Run the whole suite**

Run: `scripts/test`
Expected: 64 passed (model and environment tests plus the 29 issue-tracker tests).

- [x] **Step 6: Commit**

```bash
git add predprey/model.py tests/test_model.py .claude/project .cc-history
git commit -m "Add SheepGrass model: grid, grass, sheep, population data"
```

**Added after the task (2026-11-11, issue #16):** `SheepGrass` rejects non-integer
`regrowth_time` and `grass_energy` with a clear `ValueError` (`0b05f6b`). Six tests
were added to `tests/test_model.py` (21 model tests in all); the whole-suite count
for Task 6 is six higher (73).
