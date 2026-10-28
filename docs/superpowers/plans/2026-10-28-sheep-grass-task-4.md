# Sheep-Grass Task 4: Sheep reproduce

**Status:** ✅ done 2026-10-28, commit `2230bcd`; `scripts/test` 48 passed.

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans (or superpowers:subagent-driven-development) for this task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** At the end of `Sheep.step()`, a sheep that is still alive reproduces with probability `reproduce_chance`: its energy is halved and a lamb with the other half is placed on the same cell.

**Master plan:** `docs/superpowers/plans/2026-09-23-sheep-grass-model.md`, Task 4. This file is the working copy of that task. Any change to the steps or code here is made in the master plan too, in the same commit; tick steps in both. The master plan's progress table is the one that counts.

**Spec:** `docs/superpowers/specs/2026-09-23-sheep-grass-model-design.md`

**Session:** `docs/superpowers/plans/2026-10-28-work-session.md`

## Where things stand (2026-10-28)

- Tasks 1–3 are done; `scripts/test` gives 45 passed (8 sheep, 5 grass, 3 environment, 29 issue-tracker).
- Issues #11 and #12 (test gaps in sheep eating and grass regrowth) were closed on 2026-10-21, so the tests this task builds on can catch those bugs.
- Step 4's sheep-test count was corrected on 2026-10-28 from 10 to 11 (issue #11 added a sheep test).
- Energy becomes fractional here (halving 9 gives 4.5). The tests compare energies only where the arithmetic is exact in floating point.
- Open issue #7 (sheep step before grass) belongs to Task 5, not here.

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

- **A sheep that starves this step must not reproduce.** Reproduction comes after the death check's `return`. Tested by `test_dying_sheep_does_not_reproduce`: if reproduction ran first, a lamb with energy 0 would be left behind.
- **A lamb born this step does not act until the next step.** Not testable in this task (no model loop yet); Mesa's `shuffle_do` copies the agent list first, which Task 5 relies on.

---

### Task 4: Sheep reproduce ✅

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
