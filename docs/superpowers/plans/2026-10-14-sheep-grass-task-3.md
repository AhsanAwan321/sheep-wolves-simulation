# Sheep-Grass Task 3: Sheep move, eat and starve

**Status:** ✅ done 2026-10-14, commit `ff15d83`; `scripts/test` 43 passed.

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans (or superpowers:subagent-driven-development) for this task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add `Sheep` to `predprey/agents.py`: each step it moves to a random neighbouring cell, loses 1 energy, eats grown grass on its new cell, and is removed when its energy reaches 0. Reproduction comes in Task 4.

**Master plan:** `docs/superpowers/plans/2026-09-23-sheep-grass-model.md`, Task 3. This file is the working copy of that task. Any change to the steps or code here is made in the master plan too, in the same commit; tick steps in both. The master plan's progress table is the one that counts.

**Spec:** `docs/superpowers/specs/2026-09-23-sheep-grass-model-design.md`

## Where things stand (2026-10-14)

- Tasks 1 (Python, Mesa, pytest) and 2 (`GrassPatch`) are done; `scripts/test` gives 36 passed (6 model, 1 plain-pytest check, 29 issue-tracker tests).
- Issue #10 is closed: plain `pytest` now works too (`pytest.ini` sets `pythonpath = .`).
- Issue #5 is closed (`764b608`): `grass_on` is a fixture in `tests/conftest.py`, so this task's tests ask for it instead of defining their own copy.
- The task's code was dry-run against Mesa 3.5.1 outside the repository on 2026-10-14: the 7 new tests pass. `CellAgent.remove()` sets `cell = None`, which also takes the sheep off its cell.
- Related open issue: #7 (sheep step before grass) belongs to Task 5, not here.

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

From the master plan's list, the one item this task owns:

- **Two sheep on one grown patch:** only the first to eat gains energy. Tested by `test_two_sheep_one_patch_only_first_eats`.

---

### Task 3: Sheep move, eat and starve ✅

**Files:**
- Modify: `predprey/agents.py` (add `Sheep`)
- Test: `tests/test_sheep.py`

**Interfaces:**
- Consumes: `GrassPatch` and `make_world` from Task 2; the `grass_on` fixture in `tests/conftest.py` (moved there for issue #5, `764b608`).
- Produces: `Sheep(model, cell, energy)`, a `CellAgent`. Attribute `energy: float`. Methods `step() -> None` (move, lose 1 energy, `eat()`, die if `energy <= 0`, then reproduce — reproduction arrives in Task 4), `eat() -> None` (eat the grass on the current cell if grown). Reads `model.grass_energy`, `model.reproduce_chance`.

- [x] **Step 1: Write the failing tests**

`tests/test_sheep.py`:
```python
from predprey.agents import Sheep


def test_sheep_on_grown_grass_eats_it(make_world, grass_on):
    model = make_world(grown=True, grass_energy=4)
    cell = model.grid.all_cells.cells[0]
    sheep = Sheep(model, cell, energy=5)
    sheep.eat()
    assert sheep.energy == 9
    assert grass_on(cell).fully_grown is False


def test_sheep_on_ungrown_grass_gains_nothing(make_world):
    model = make_world(grown=False)
    sheep = Sheep(model, model.grid.all_cells.cells[0], energy=5)
    sheep.eat()
    assert sheep.energy == 5


def test_two_sheep_one_patch_only_first_eats(make_world):
    model = make_world(grown=True, grass_energy=4)
    cell = model.grid.all_cells.cells[0]
    first = Sheep(model, cell, energy=5)
    second = Sheep(model, cell, energy=5)
    first.eat()
    second.eat()
    assert first.energy == 9
    assert second.energy == 5


def test_step_costs_one_energy_without_grass(make_world):
    model = make_world(grown=False)
    sheep = Sheep(model, model.grid.all_cells.cells[0], energy=5)
    sheep.step()
    assert sheep.energy == 4


def test_sheep_that_runs_out_of_energy_is_removed(make_world):
    model = make_world(grown=False)
    sheep = Sheep(model, model.grid.all_cells.cells[0], energy=1)
    sheep.step()
    assert sheep not in model.agents
    assert sheep.cell is None
    assert all(sheep not in cell.agents for cell in model.grid.all_cells)


def test_sheep_on_last_energy_that_finds_grass_survives(make_world):
    # On a 3x3 torus every other cell is a neighbour, and all are grown.
    model = make_world(grown=True, grass_energy=4)
    sheep = Sheep(model, model.grid.all_cells.cells[0], energy=1)
    sheep.step()
    assert sheep in model.agents
    assert sheep.energy == 4


def test_sheep_only_moves_to_neighbouring_cells(make_world):
    model = make_world(width=6, height=6, grown=False)
    sheep = Sheep(model, model.grid.all_cells.cells[0], energy=100)
    for _ in range(20):
        before = sheep.cell
        sheep.step()
        assert sheep.cell in before.neighborhood.cells
```

- [x] **Step 2: Run the tests to confirm they fail**

Run: `python -m pytest tests/test_sheep.py -v`
Expected: FAIL with `ImportError: cannot import name 'Sheep'`.

- [x] **Step 3: Implement Sheep (no reproduction yet)**

In `predprey/agents.py`, change the import line to:
```python
from mesa.discrete_space import CellAgent, FixedAgent
```
and add below `GrassPatch`:
```python
class Sheep(CellAgent):
    """Moves to a random neighbouring cell, eats grass, and starves without it."""

    def __init__(self, model, cell, energy):
        super().__init__(model)
        self.cell = cell
        self.energy = energy

    def step(self):
        self.cell = self.cell.neighborhood.select_random_cell()
        self.energy -= 1
        self.eat()
        if self.energy <= 0:
            self.remove()
            return

    def eat(self):
        grass = next(a for a in self.cell.agents if isinstance(a, GrassPatch))
        if grass.fully_grown:
            grass.get_eaten()
            self.energy += self.model.grass_energy
```

- [x] **Step 4: Run the tests to confirm they pass**

Run: `python -m pytest tests/test_sheep.py -v`
Expected: 7 passed.

- [x] **Step 5: Run the whole suite**

Run: `scripts/test`
Expected: 43 passed (model and environment tests plus the 29 issue-tracker tests).

- [x] **Step 6: Commit**

```bash
git add predprey/agents.py tests/test_sheep.py .claude/project .cc-history
git commit -m "Add Sheep: move to a neighbour, eat grass, starve at zero energy"
```

**Added after the task (2026-10-21, issue #11):** `test_sheep_eats_on_the_cell_it_moves_to`
in `tests/test_sheep.py` checks that a sheep eats on the cell it moved to, not
the one it left. Shown failing against eat-then-move in `ae89727`, passing in
`3933b68`. `tests/test_sheep.py` now has 8 tests; whole-suite counts for later tasks
are one higher (Task 4: 47, Task 5: 55, Task 6: 58).
