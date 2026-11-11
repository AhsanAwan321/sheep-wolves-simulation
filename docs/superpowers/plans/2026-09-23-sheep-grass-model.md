# Sheep and Grass Model Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Install Python and Mesa in the dev container, then build a headless Mesa model where sheep move, eat grass, reproduce and starve on a grid, with tests run by `scripts/test`.

**Architecture:** One package, `predprey/`, holding the agents (`GrassPatch`, `Sheep`) and the model (`SheepGrass`). Agents read their tuning numbers (`grass_energy`, `regrowth_time`, `reproduce_chance`) from the model, so agent tests can use a tiny hand-built world instead of the full model. `run.py` at the root runs the model headless and prints the population table.

**Tech Stack:** Python 3.12, Mesa 3.5 (`mesa.discrete_space`), pytest.

**Spec:** `docs/superpowers/specs/2026-09-23-sheep-grass-model-design.md`

## Progress

| | Task | Done | Commit |
|---|---|---|---|
| ✅ | 1. Python, Mesa and pytest in the container and CI | 2026-09-30 | 27acdfa, 00a6e46 |
| ✅ | 2. GrassPatch | 2026-09-30 | 8c2ad64 |
| ✅ | 3. Sheep move, eat and starve ([working file](2026-10-14-sheep-grass-task-3.md)) | 2026-10-14 | ff15d83 |
| ✅ | 4. Sheep reproduce ([working file](2026-10-28-sheep-grass-task-4.md)) | 2026-10-28 | 2230bcd |
| ✅ | 5. The SheepGrass model ([working file](2026-11-04-sheep-grass-task-5.md)) | 2026-11-04 | 800ab6b |
| ✅ | 6. Headless run and the grass-limits-sheep check ([working file](2026-11-11-sheep-grass-task-6.md)) | 2026-11-11 | d9558ec, 79a4b32 |

**Keeping this up to date:** as each step is finished, tick its box
(`- [ ]` → `- [x]`). When a task's tests pass, change its row here to ✅ and
fill in the date and the short hash of the task's code commit, and add ✅ to
the end of the task's heading. Do this in a follow-up commit right after the
task's commit (the hash isn't known until then), message
`Plan: mark Task N done`. A task is only ✅ when `scripts/test` passes.

**One file per task, from Task 3 on:** when a task starts, its section is
copied into its own working file,
`docs/superpowers/plans/YYYY-MM-DD-sheep-grass-task-N.md`, with the context
needed to do it on its own. This plan stays the master: any change to a task's
steps or code is made in both files in the same commit, and the progress table
here is the one that counts.

## Global Constraints

- Python **3.12**, in the container (dev container Feature) and in CI (`actions/setup-python`). Mesa 3.5 requires Python >= 3.12.
- Dependencies: `mesa>=3.5,<4`, `networkx` (Mesa imports it but does not require it) and `pytest`, in `requirements.txt`. No `mesa[rec]`, no visualization.
- Randomness only through the model's generator (`self.random` / `agent.random`), seeded with `rng=<int>`. Never `import random` in model code. Mesa 3.5 deprecates `seed=`; use `rng=`.
- `scripts/test` is the one test command; it must exit non-zero when a test fails.
- Grid: `OrthogonalMooreGrid`, `torus=True`, default capacity (unlimited agents per cell).
- Defaults: 20×20 grid, 100 sheep, `grass_energy=4`, `regrowth_time=30`, `reproduce_chance=0.04`. (2026-11-11: `regrowth_time` default changed to 15 in Task 6, `79a4b32`; the code blocks in Tasks 2–5 show 30 as they were written.)
- Do not change the three environment invariants (see `.devcontainer/README.md`). Run `bash .devcontainer/verify.sh` after touching `.devcontainer/`.
- Commit `.claude/project/` and `.cc-history/` with each commit. Push to `main` only when the student says so (the plan pushes at the end of Tasks 1 and 6).

## Review Focus

Things the spec implies but does not spell out, most likely to bite first. Each has a test in the task named.

1. **No sheep at the start** (`initial_sheep=0`): `agents_by_type[Sheep]` does not exist yet and raises `KeyError`. Expected: the model builds, `running` is `False`, and `step()` still works. *(Task 5)*
2. **Every sheep dies mid-run, then the model is stepped again:** expected no crash; `Sheep` column reads 0. *(Task 5)*
3. **`grass_energy=0`:** starting energy is drawn from `[1, 2 * grass_energy]` = `[1, 0]`, which makes `randint` raise. Expected: the model builds, and each sheep starts with energy 1. *(Task 5)*
4. **Two sheep on one grown patch:** expected only the first to eat gains energy. *(Task 3)*
5. **A grid that isn't square** (`width != height`): expected one grass patch per cell, `width * height` in total. *(Task 5)*

## File Structure

| File | Responsibility |
|---|---|
| `.devcontainer/devcontainer.json` | Modify: add the Python Feature |
| `.devcontainer/post-create.sh` | Modify: install `requirements.txt` |
| `requirements.txt` | Create: Python dependencies |
| `scripts/test` | Modify: run pytest |
| `.github/workflows/test.yml` | Modify: set up Python in CI |
| `.gitignore` | Modify: ignore Python caches |
| `predprey/__init__.py` | Create: empty package marker |
| `predprey/agents.py` | Create: `GrassPatch`, `Sheep` |
| `predprey/model.py` | Create: `SheepGrass` model, reporter functions |
| `run.py` | Create: headless run |
| `tests/conftest.py` | Create: `make_world` fixture (tiny hand-built world) |
| `tests/test_environment.py` | Create: Mesa is importable, right version |
| `tests/test_grass.py` | Create: `GrassPatch` tests |
| `tests/test_sheep.py` | Create: `Sheep` tests |
| `tests/test_model.py` | Create: `SheepGrass` tests |
| `tests/test_run.py` | Create: `run.py` and long-run behaviour tests |

---

### Task 1: Python, Mesa and pytest in the container and CI ✅

This task ends with a container rebuild, which **ends the Claude session**. Commit and push before the rebuild; continue in a new session afterwards.

**Files:**
- Modify: `.devcontainer/devcontainer.json` (the `features` block)
- Modify: `.devcontainer/post-create.sh` (append at the end)
- Create: `requirements.txt`
- Modify: `scripts/test` (last line)
- Modify: `.github/workflows/test.yml` (the `steps` list)
- Modify: `.gitignore`
- Modify: `docs/superpowers/specs/2026-09-23-sheep-grass-model-design.md`
- Test: `tests/test_environment.py`

**Interfaces:**
- Produces: `python` 3.12 on `PATH` with `mesa` and `pytest` importable; `scripts/test` runs `python -m pytest -q` from the repository root, so `predprey` and `run` are importable in tests.

- [x] **Step 1: Write the failing test**

`tests/test_environment.py`:
```python
import sys

import mesa


def test_python_is_3_12():
    assert sys.version_info[:2] == (3, 12)


def test_mesa_is_3_5_or_later():
    major, minor = (int(part) for part in mesa.__version__.split(".")[:2])
    assert major == 3 and minor >= 5
```

- [x] **Step 2: Point `scripts/test` at pytest**

Replace the last line of `scripts/test`:
```bash
echo "No tests yet. Edit scripts/test when there are some."
```
with:
```bash
python -m pytest -q
```

- [x] **Step 3: Run it to confirm it fails**

Run: `scripts/test`
Expected: FAIL. Either `python: command not found` or `No module named pytest`. Check the exit code with `echo $?`: it must be non-zero.

- [x] **Step 4: Add the dependency file**

`requirements.txt`:
```
mesa>=3.5,<4
networkx
pytest
```
(`networkx` added 2026-09-30 after CI failed without it: Mesa 3.5.1 imports it on `import mesa` but lists it only as an optional extra.)

- [x] **Step 5: Add the Python Feature**

In `.devcontainer/devcontainer.json`, add a third entry to `features`, after `claude-code`:
```jsonc
    // Claude Code, from Anthropic's own dev container Feature.
    "ghcr.io/anthropics/devcontainer-features/claude-code:1.0": {},
    // Python for the project. 3.12 because Mesa 3.5 needs >= 3.12, and CI
    // (.github/workflows/test.yml) pins the same version.
    "ghcr.io/devcontainers/features/python:1": { "version": "3.12" }
```
Invariant check: this touches invariant 1 only. A Feature comes from a public registry and uses no host path, so Codespaces and local Docker both still build it.

- [x] **Step 6: Install requirements on every container build**

Append to `.devcontainer/post-create.sh`, after `.devcontainer/link-claude-project.sh` and before the `# Not here:` comment:
```bash

# 4. The project's Python dependencies (requirements.txt).
python -m pip install -r requirements.txt
```
Also change the header comment `Three jobs, all idempotent.` to `Four jobs, all idempotent.`

- [x] **Step 7: Set up Python in CI**

In `.github/workflows/test.yml`, replace the `steps` list with:
```yaml
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - run: python -m pip install -r requirements.txt
      - run: scripts/test
```

- [x] **Step 8: Ignore Python caches**

Append to `.gitignore`, before `# OS noise`:
```
# Python caches
__pycache__/
.pytest_cache/

```

- [x] **Step 9: Bring the spec in line with what we learned**

In `docs/superpowers/specs/2026-09-23-sheep-grass-model-design.md`:
- Part 1 table, `requirements.txt` row: `mesa>=3.0,<4` → `mesa>=3.5,<4`.
- After the *Why a Feature and 3.12* paragraph, add: `Mesa 3.5 itself requires Python >= 3.12.`
- Parameter table: `seed` → `rng`, and add below the table: `Mesa 3.5 deprecates seed= in favour of rng=; an integer rng gives reproducible runs.`
- *Headless run*: `SheepGrass(seed=42)` → `SheepGrass(rng=42)`.
- After *Initial sheep go on random cells…*: `If 2 * grass_energy is below 1, sheep start with energy 1.`

- [x] **Step 10: Commit and push**

```bash
git add requirements.txt scripts/test .devcontainer/devcontainer.json .devcontainer/post-create.sh .github/workflows/test.yml .gitignore tests/test_environment.py docs/superpowers/specs/2026-09-23-sheep-grass-model-design.md .claude/project .cc-history
git commit -m "Add Python 3.12, Mesa and pytest to the container and CI"
git push origin main
```
Ask the student before pushing. CI does not use the container; it installs its own Python, so it should go **green** on this push even before the rebuild. If it is red, read the Actions log before going further.

- [x] **Step 11: Rebuild the container (student)**

Command Palette → **Dev Containers: Rebuild Container** (locally) or **Codespaces: Rebuild Container**. This ends the Claude session. Open a new one afterwards.

- [x] **Step 12: Verify (new session)**

Run:
```bash
bash .devcontainer/verify.sh
python --version
scripts/test
```
Expected: `verify.sh` all checks pass; `Python 3.12.x`; `2 passed`.

If `post-create.sh` failed on `pip install` with a permission error, change its line to `python -m pip install --user -r requirements.txt`, rerun `bash .devcontainer/post-create.sh`, and commit that fix with a message saying why.

---

### Task 2: GrassPatch ✅

**Files:**
- Create: `predprey/__init__.py` (empty)
- Create: `predprey/agents.py`
- Create: `tests/conftest.py`
- Test: `tests/test_grass.py`

**Interfaces:**
- Consumes: Mesa 3.5 (`mesa.Model`, `mesa.discrete_space.FixedAgent`, `OrthogonalMooreGrid`).
- Produces:
  - `GrassPatch(model, cell, fully_grown: bool, countdown: int)`, a `FixedAgent`. Attributes `fully_grown: bool`, `countdown: int`. Methods `step() -> None`, `get_eaten() -> None`. Reads `model.regrowth_time`.
  - `make_world` pytest fixture: a function `make_world(width=3, height=3, grown=False, grass_energy=4, regrowth_time=30, reproduce_chance=0.0) -> mesa.Model` returning a plain `Model(rng=1)` with a torus `OrthogonalMooreGrid` at `model.grid`, one `GrassPatch` per cell (all with `fully_grown=grown`, `countdown=regrowth_time`), and the three tuning numbers set as model attributes.

- [x] **Step 1: Write the fixture and failing tests**

`predprey/__init__.py`: empty file.

`tests/conftest.py`:
```python
import pytest
from mesa import Model
from mesa.discrete_space import OrthogonalMooreGrid

from predprey.agents import GrassPatch


def _make_world(
    width=3,
    height=3,
    grown=False,
    grass_energy=4,
    regrowth_time=30,
    reproduce_chance=0.0,
):
    """A bare Mesa model with a grid and grass, but no SheepGrass logic.

    Agent tests use this so they can place every agent by hand.
    """
    model = Model(rng=1)
    model.grass_energy = grass_energy
    model.regrowth_time = regrowth_time
    model.reproduce_chance = reproduce_chance
    model.grid = OrthogonalMooreGrid((width, height), torus=True, random=model.random)
    for cell in model.grid.all_cells:
        GrassPatch(model, cell, fully_grown=grown, countdown=regrowth_time)
    return model


@pytest.fixture
def make_world():
    return _make_world
```

`tests/test_grass.py`:
```python
from predprey.agents import GrassPatch


def grass_on(cell):
    return next(a for a in cell.agents if isinstance(a, GrassPatch))


def test_eaten_grass_is_not_grown(make_world):
    model = make_world(grown=True)
    grass = grass_on(model.grid.all_cells.cells[0])
    grass.get_eaten()
    assert grass.fully_grown is False
    assert grass.countdown == model.regrowth_time


def test_eaten_grass_regrows_after_exactly_regrowth_time_steps(make_world):
    model = make_world(grown=True, regrowth_time=5)
    grass = grass_on(model.grid.all_cells.cells[0])
    grass.get_eaten()
    for _ in range(4):
        grass.step()
    assert grass.fully_grown is False
    grass.step()
    assert grass.fully_grown is True


def test_grown_grass_stays_grown(make_world):
    model = make_world(grown=True)
    grass = grass_on(model.grid.all_cells.cells[0])
    for _ in range(50):
        grass.step()
    assert grass.fully_grown is True


def test_patch_starting_ungrown_uses_its_own_countdown(make_world):
    model = make_world(grown=True, regrowth_time=30)
    cell = model.grid.all_cells.cells[0]
    grass_on(cell).remove()
    grass = GrassPatch(model, cell, fully_grown=False, countdown=2)
    grass.step()
    assert grass.fully_grown is False
    grass.step()
    assert grass.fully_grown is True
```

- [x] **Step 2: Run the tests to confirm they fail**

Run: `python -m pytest tests/test_grass.py -v`
Expected: FAIL with `ModuleNotFoundError: No module named 'predprey.agents'` (or `ImportError: cannot import name 'GrassPatch'`).

- [x] **Step 3: Implement GrassPatch**

`predprey/agents.py`:
```python
from mesa.discrete_space import FixedAgent


class GrassPatch(FixedAgent):
    """The grass on one cell: grown, or counting down until it regrows."""

    def __init__(self, model, cell, fully_grown, countdown):
        super().__init__(model)
        self.cell = cell
        self.fully_grown = fully_grown
        self.countdown = countdown

    def step(self):
        if self.fully_grown:
            return
        self.countdown -= 1
        if self.countdown <= 0:
            self.fully_grown = True
            self.countdown = self.model.regrowth_time

    def get_eaten(self):
        self.fully_grown = False
        self.countdown = self.model.regrowth_time
```

- [x] **Step 4: Run the tests to confirm they pass**

Run: `python -m pytest tests/test_grass.py -v`
Expected: 4 passed.

- [x] **Step 5: Run the whole suite**

Run: `scripts/test`
Expected: 6 passed.

- [x] **Step 6: Commit**

```bash
git add predprey/__init__.py predprey/agents.py tests/conftest.py tests/test_grass.py .claude/project .cc-history
git commit -m "Add GrassPatch: eaten grass regrows after regrowth_time steps"
```

---

### Task 3: Sheep move, eat and starve ✅

**Working file:** `docs/superpowers/plans/2026-10-14-sheep-grass-task-3.md`. Tick steps in both files.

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
are one higher (Task 4: 47, Task 5: 55, Task 6: 58; issue #12 then added one more:
48, 56, 59).

---

### Task 4: Sheep reproduce ✅

**Working file:** `docs/superpowers/plans/2026-10-28-sheep-grass-task-4.md`. Tick steps in both files.

**Note (2026-10-21):** issues #11 and #12 added one test each to `tests/test_sheep.py` and `tests/test_grass.py` after Tasks 2–3; the whole-suite counts below include them.

**Files:**
- Modify: `predprey/agents.py` (end of `Sheep.step`)
- Test: `tests/test_sheep.py` (append)

**Interfaces:**
- Consumes: `Sheep`, `make_world`.
- Produces: `Sheep.step()` now ends with: with probability `model.reproduce_chance`, halve `energy` and create `Sheep(model, self.cell, energy)` (the lamb).

- [x] **Step 1: Write the failing tests**

Append to `tests/test_sheep.py`:
```python
def sheep_in(model):
    return [a for a in model.agents if isinstance(a, Sheep)]


def test_sheep_always_reproduces_when_chance_is_one(make_world):
    model = make_world(grown=False, reproduce_chance=1.0)
    parent = Sheep(model, model.grid.all_cells.cells[0], energy=10)
    parent.step()  # 10 - 1 = 9 energy, then split
    flock = sheep_in(model)
    assert len(flock) == 2
    lamb = next(s for s in flock if s is not parent)
    assert lamb.cell is parent.cell
    assert parent.energy + lamb.energy == 9
    assert parent.energy == lamb.energy


def test_sheep_never_reproduces_when_chance_is_zero(make_world):
    model = make_world(grown=False, reproduce_chance=0.0)
    Sheep(model, model.grid.all_cells.cells[0], energy=10)
    for sheep in sheep_in(model):
        sheep.step()
    assert len(sheep_in(model)) == 1


def test_dying_sheep_does_not_reproduce(make_world):
    model = make_world(grown=False, reproduce_chance=1.0)
    Sheep(model, model.grid.all_cells.cells[0], energy=1)
    sheep_in(model)[0].step()
    assert sheep_in(model) == []
```

- [x] **Step 2: Run the tests to confirm they fail**

Run: `python -m pytest tests/test_sheep.py -v`
Expected: `test_sheep_always_reproduces_when_chance_is_one` FAILS (`assert 1 == 2`); the other two new tests pass already, since there is no reproduction yet (1 failed, 10 passed).

- [x] **Step 3: Implement reproduction**

In `predprey/agents.py`, at the end of `Sheep.step`, after the `return` inside the death check:
```python
        if self.random.random() < self.model.reproduce_chance:
            self.energy /= 2
            Sheep(self.model, self.cell, self.energy)
```

- [x] **Step 4: Run the tests to confirm they pass**

Run: `python -m pytest tests/test_sheep.py -v`
Expected: 11 passed (8 from Task 3 and issue #11, plus these 3).

- [x] **Step 5: Run the whole suite**

Run: `scripts/test`
Expected: 48 passed (model and environment tests plus the 29 issue-tracker tests).

- [x] **Step 6: Commit**

```bash
git add predprey/agents.py tests/test_sheep.py .claude/project .cc-history
git commit -m "Sheep reproduce: split energy with a lamb on the same cell"
```

---

### Task 5: The SheepGrass model ✅

**Note (2026-10-28):** issue #13 added a sheep test after Task 4, so the whole-suite counts below are one higher. Open issues #7 (sheep step before grass) and #14 (lambs wait a step) both belong to this task.

**Note (2026-11-04):** the last two tests in Step 1 close #7 and #14 (dry-run outside the repository: each fails when its rule is broken — grass stepped before sheep, or lambs stepped in their birth step — and passes otherwise). Step 4 and 5 counts include them. Issue #6 was decided the same day (regrowth takes at least one step): `test_regrowth_time_below_one_is_rejected` and the check at the top of `SheepGrass.__init__` close it. Issue #15 (from the pre-review) adds the last four tests in Step 1: about half the grass starts grown, staggered countdowns, varied starting energy and cells, and a new random sheep order each step; each fails when its rule is broken (dry-run). Also found: `SheepGrass(regrowth_time=0)` raises `ValueError` in `randint(1, regrowth_time)`; see issue #6, decided before this task.

**Working file:** `docs/superpowers/plans/2026-11-04-sheep-grass-task-5.md`. Tick steps in both files.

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

---

### Task 6: Headless run and the grass-limits-sheep check ✅

**Working file:** `docs/superpowers/plans/2026-11-11-sheep-grass-task-6.md`. Tick steps in both files.

**Note (2026-11-04, from the Task 5 pre-review):** with the default parameters, seeds 1–40 all keep sheep alive for 200 steps, but several runs dip to 6–8 sheep (rng=42: low 8, high 101). The defaults are close to dying out; say so in the spec's *Open questions* in Step 6.

**Files:**
- Create: `run.py`
- Test: `tests/test_run.py`
- Modify: `docs/superpowers/specs/2026-09-23-sheep-grass-model-design.md` (*Open questions*)

**Interfaces:**
- Consumes: `SheepGrass`, `count_sheep`.
- Produces: `run.run(model, steps: int) -> pandas.DataFrame` (steps until `steps` or until `model.running` is `False`, returns the data table); `python run.py` prints the last 10 rows of a 200-step run with `rng=42`.

- [x] **Step 1: Write the failing tests**

`tests/test_run.py`:
```python
from predprey.model import SheepGrass
from run import run


def test_run_returns_one_row_per_step():
    table = run(SheepGrass(rng=1), steps=10)
    assert len(table) == 10


def test_run_stops_early_when_sheep_die_out():
    model = SheepGrass(initial_sheep=10, grass_energy=0, reproduce_chance=0.0, rng=1)
    table = run(model, steps=100)
    assert len(table) == 1


def test_grass_keeps_sheep_alive_but_limited():
    table = run(SheepGrass(rng=42), steps=200)
    assert len(table) == 200, "sheep died out before step 200"
    assert table["Sheep"].iloc[-1] > 0
    assert table["Sheep"].max() <= 1000
```

- [x] **Step 2: Run the tests to confirm they fail**

Run: `python -m pytest tests/test_run.py -v`
Expected: FAIL with `ModuleNotFoundError: No module named 'run'`.

- [x] **Step 3: Implement run.py**

`run.py`:
```python
"""Run the sheep and grass model with no graphics and print the populations."""

from predprey.model import SheepGrass


def run(model, steps):
    for _ in range(steps):
        if not model.running:
            break
        model.step()
    return model.datacollector.get_model_vars_dataframe()


if __name__ == "__main__":
    table = run(SheepGrass(rng=42), steps=200)
    print(table.tail(10))
```

- [x] **Step 4: Run the tests to confirm they pass**

Run: `python -m pytest tests/test_run.py -v`
Expected: 3 passed.

If `test_grass_keeps_sheep_alive_but_limited` fails, that is a finding about the parameters, not a coding bug to hide. Stop and show the student the output of `python run.py` and the failing numbers. The student decides whether to change the defaults (and the spec) or the check.

- [x] **Step 5: Look at the run**

Run: `python run.py`
Expected: a 10-row table, steps 190–199, with `Sheep` and `Grass` columns. Show it to the student: does the sheep count level off, swing, or drift?

- [x] **Step 6: Record the answer in the spec**

In the spec's *Open questions* section, replace the bullet with what `python run.py` showed, e.g.:
```markdown
- Are the default parameters any good? With `rng=42`, after 200 steps there
  were <N> sheep and <G> grown patches; the sheep count <levelled off around
  N / swung between A and B / ...>. Defaults kept.
```
using the real numbers from Step 5, and change the spec's status line to `**Status:** implemented 2026-MM-DD` with the real date.

**What happened at Steps 5–6 (2026-11-11):** the student read the run (sheep crash
to 8 by step 24 at `rng=42`) and asked for a softer crash. In a scratch copy, more
starting grass made it worse and faster regrowth softened it most; the student
chose `regrowth_time` 15 (`79a4b32`), with wolves in mind. A fourth test,
`test_default_run_has_a_soft_early_crash` (sheep ≥ 40 for the first 50 steps at
`rng=42`), was committed failing first (`db85922`, low 8) and passes with 15
(low 55). So Step 4 has 4 tests and Step 7 74 passed. The spec's open question is
answered with both runs.

- [x] **Step 7: Run the whole suite**

Run: `scripts/test`
Expected: 73 passed (model and environment tests plus the 29 issue-tracker tests); 74 after the soft-crash test.

- [x] **Step 8: Commit and push**

```bash
git add run.py tests/test_run.py docs/superpowers/specs/2026-09-23-sheep-grass-model-design.md .claude/project .cc-history
git commit -m "Add headless run.py; check that grass limits the sheep"
git push origin main   # ask the student first
```
Then check the Actions tab: CI should be green with 73 tests (74 after the soft-crash test).
