# Sheep-Grass Task 6: Headless run and the grass-limits-sheep check

**Status:** ✅ done 2026-11-11, commits `d9558ec`, `db85922` (red), `79a4b32`; `scripts/test` 74 passed. The sheep-grass plan is complete.

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans (or superpowers:subagent-driven-development) for this task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** `run.py`: a `run(model, steps)` function that steps the model until `steps` or until the sheep die out and returns the data table, and `python run.py`, which prints the last 10 rows of a 200-step run with `rng=42`. A test checks that grass keeps the sheep alive but limited.

**Master plan:** `docs/superpowers/plans/2026-09-23-sheep-grass-model.md`, Task 6 (the last). This file is the working copy of that task. Any change to the steps or code here is made in the master plan too, in the same commit; tick steps in both. The master plan's progress table is the one that counts.

**Spec:** `docs/superpowers/specs/2026-09-23-sheep-grass-model-design.md`

**Session:** `docs/superpowers/plans/2026-11-11-work-session.md`

## Where things stand (2026-11-11)

- Tasks 1–5 are done; `scripts/test` gives 70 passed (21 model, 12 sheep, 5 grass, 3 environment, 29 issue-tracker).
- Dry-run outside the repository on 2026-11-11: the 3 tests pass; with grass that is never used up (`get_eaten()` doing nothing) the sheep reach 212,980 by step 200 and `test_grass_keeps_sheep_alive_but_limited` fails, so the check does test that grass limits the sheep.
- With `rng=42` the dry run went: 98 sheep at step 0, a crash to 8 at step 24, a recovery to about 50 around steps 120–140, then about 25 at step 199 (grass 197 of 400 grown).
- Step 8's CI count corrected on 2026-11-11 from 27 to 73.

## Global Constraints

- Python **3.12**, in the container (dev container Feature) and in CI (`actions/setup-python`). Mesa 3.5 requires Python >= 3.12.
- Dependencies: `mesa>=3.5,<4`, `networkx` (Mesa imports it but does not require it) and `pytest`, in `requirements.txt`. No `mesa[rec]`, no visualization.
- Randomness only through the model's generator (`self.random` / `agent.random`), seeded with `rng=<int>`. Never `import random` in model code. Mesa 3.5 deprecates `seed=`; use `rng=`.
- `scripts/test` is the one test command; it must exit non-zero when a test fails.
- Grid: `OrthogonalMooreGrid`, `torus=True`, default capacity (unlimited agents per cell).
- Defaults: 20×20 grid, 100 sheep, `grass_energy=4`, `regrowth_time=30`, `reproduce_chance=0.04`.
- Do not change the three environment invariants (see `.devcontainer/README.md`). Run `bash .devcontainer/verify.sh` after touching `.devcontainer/`.
- Commit `.claude/project/` and `.cc-history/` with each commit. Push to `main` only when the student says so (the plan pushes at the end of Tasks 1 and 6).

---

### Task 6: Headless run and the grass-limits-sheep check ✅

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
