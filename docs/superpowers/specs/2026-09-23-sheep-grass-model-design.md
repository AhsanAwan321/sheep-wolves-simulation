# Sheep and grass: the first predator-prey slice

**Date:** 2026-09-23
**Status:** implemented 2026-11-11

## Goal

The project is an agent-based predator-prey simulation built on
[Mesa](https://mesa.readthedocs.io/) in Python: animals move on a grid, eat,
reproduce, and die. This spec covers the first slice only:

1. Python and Mesa installed in the dev container, reproducibly.
2. A headless model with **sheep and grass**, no wolves. Sheep move, eat grass,
   reproduce, and starve; grass is eaten and regrows. The sheep population
   should settle around what the grass can feed instead of exploding or dying out.
3. Tests that run through `scripts/test`, locally and in CI.

## Out of scope (later specs)

- Wolves (predators). The design leaves room for them; see *Extending to wolves*.
- Browser visualization (`mesa[rec]` / Solara, forwarded port).
- Parameter sweeps, batch runs, charts.

## Part 1: Environment

| File | Change |
|---|---|
| `.devcontainer/devcontainer.json` | Add the Feature `ghcr.io/devcontainers/features/python:1` with `"version": "3.12"`, after the existing two. |
| `requirements.txt` (new) | `mesa>=3.5,<4`, `networkx` and `pytest`. Plain `mesa`, no `[rec]` extra. |
| `.devcontainer/post-create.sh` | Append `pip install -r requirements.txt`. |
| `scripts/test` | Replace the placeholder with `python -m pytest -q`. |
| `.github/workflows/test.yml` | Before `scripts/test`: `actions/setup-python@v5` (3.12) and `pip install -r requirements.txt`. |

**Why a Feature and 3.12:** the base image's system Python (3.14) has no pip
and is not ours to pin; the container README prefers Features. 3.12 has wheels
for all of Mesa's dependencies. CI and the container use the same version.
Mesa 3.5 itself requires Python >= 3.12.

**Why `networkx`:** Mesa 3.5.1 imports it on `import mesa` but declares it
only as an optional extra. CI failed on the first push without it
(2026-09-30, `ModuleNotFoundError: No module named 'networkx'`).

**Invariants:** touches invariant 1 (Codespaces and local Docker). A Feature is
pulled from a public registry and uses no host path, so both still work.
The `post-create.sh` change is additive and leaves invariant 3's linking alone.
`verify.sh` must still pass after the rebuild.

**Done when:** after a rebuild, `python -c "import mesa"` works,
`bash .devcontainer/verify.sh` passes, and `scripts/test` runs pytest.

## Part 2: The model

### Layout

```
predprey/
  __init__.py
  agents.py      # Sheep, GrassPatch
  model.py       # SheepGrass model
run.py           # headless run: N steps, prints population table
tests/
  test_agents.py
  test_model.py
```

### Grid

`mesa.discrete_space.OrthogonalMooreGrid`, 20×20, `torus=True` (edges wrap,
so no cell has fewer neighbours). Built with the model's `random` so a seed
fixes everything.

### GrassPatch (one per cell, `FixedAgent`)

- `fully_grown: bool`, `countdown: int`.
- `step()`: if not grown, decrement `countdown`; at 0, become grown and reset
  `countdown` to `regrowth_time`.
- `get_eaten()`: set `fully_grown = False`, `countdown = regrowth_time`.
- Initial state: each patch is grown with probability 0.5; ungrown patches
  start with a random countdown in `[1, regrowth_time]`, so regrowth is
  staggered rather than all at once.

### Sheep (`CellAgent`)

Has `energy`. Each `step()`, in this order:

1. **Move** to a random cell in its Moore neighbourhood (8 cells).
2. **Lose** 1 energy.
3. **Eat**: if the grass on the new cell is grown, eat it (`get_eaten()`)
   and gain `grass_energy`.
4. **Die** if `energy <= 0` (`self.remove()`), and stop.
5. **Reproduce** with probability `reproduce_chance`: halve own energy and
   create a lamb on the same cell with the other half.

Eating comes before the death check, so a sheep on 1 energy that finds grass
survives. Several sheep may share a cell; only the first to act that step
gets the grass.

### SheepGrass model

Parameters, with defaults (taken from Mesa's own wolf-sheep example as a
starting point; expect to tune them):

| Parameter | Default |
|---|---|
| `width`, `height` | 20, 20 |
| `initial_sheep` | 100 |
| `grass_energy` | 4 |
| `regrowth_time` | 15 (was 30 until 2026-11-11; see below) |
| `reproduce_chance` | 0.04 |
| `rng` | `None` |

Mesa 3.5 deprecates `seed=` in favour of `rng=`; an integer `rng` gives
reproducible runs.

`regrowth_time` defaults to 15 (changed from 30 on 2026-11-11, the student's
decision). With 30, the starting sheep crashed to a handful before eaten grass
came back (median low over 20 seeds: 11; 8 at `rng=42`). Trying the three
ways to give the sheep more grass in a scratch copy: more grass grown at the
start made the crash *worse* (it is all eaten at once and all regrows 30 steps
later), `grass_energy` 6 helped (median low 37), and faster regrowth helped
most (20: 33; 15: 52). The student chose 15 because wolves, added later, will
pull the sheep count down further, so the sheep need the headroom.

`regrowth_time` must be at least 1: eaten grass always takes at least one step
to regrow (decided 2026-11-04, issue #6). `SheepGrass` raises `ValueError`
for a `regrowth_time` below 1. Otherwise 0 would silently behave like 1 for
eaten grass, and starting countdowns (`randint(1, regrowth_time)`) would crash.

`regrowth_time` and `grass_energy` must be integers: they count steps and
energy points (decided 2026-11-11, issue #16). `SheepGrass` raises
`ValueError` naming the setting for anything else, including `2.5` and `3.0`.
Integer-like values such as numpy integers are accepted.

Initial sheep go on random cells with energy drawn from
`[1, 2 * grass_energy]`. If `2 * grass_energy` is below 1, sheep start with
energy 1.

`step()`:

1. All sheep act, in random order (`agents_by_type[Sheep].shuffle_do("step")`).
   Lambs born during this step do not act until the next one.
2. All grass patches advance (`agents_by_type[GrassPatch].do("step")`).
3. `DataCollector` records `Sheep` (count) and `Grass` (grown patch count).

`model.running` becomes `False` when no sheep are left.

### Headless run

`python run.py` builds `SheepGrass(rng=42)`, runs 200 steps (or until
`running` is false), and prints the last rows of
`datacollector.get_model_vars_dataframe()`.

## Testing

All tests use fixed seeds or place agents by hand, so results are exact and
repeatable. Written test-first.

**Agents (small, hand-built grids):**

- A sheep that ends a step at 0 energy is removed from the model and its cell.
- A sheep on grown grass gains `grass_energy`, and the grass becomes ungrown.
- A sheep on ungrown grass gains nothing.
- A sheep on 1 energy that lands on grown grass survives.
- With `reproduce_chance=1`, a step produces a lamb on the same cell, and the
  two energies add up to the parent's energy before splitting.
- With `reproduce_chance=0`, no lamb.
- Eaten grass is grown again exactly `regrowth_time` steps later, not before.
- Sheep only ever move to a neighbouring cell.

**Model:**

- Construction places `initial_sheep` sheep and one grass patch per cell.
- After `n` steps the data table has `n` rows and columns `Sheep`, `Grass`.
- Same seed gives identical tables; seeds 1 and 2 give different ones.
- With `initial_sheep=0` the model stops running immediately.
- Behavioural check: with defaults and a fixed seed, sheep are still alive
  after 200 steps, and the count never exceeds 1000 (400 cells of grass
  worth 4 energy each cannot feed more for long). This is the test that tells us the grass actually limits
  the population; if tuning breaks it, we find out.

## Extending to wolves

Wolves will be a second `CellAgent` with the same move → lose energy → eat →
die → reproduce loop, eating a sheep on their cell instead of grass. To keep
that easy, the shared loop may be pulled into an `Animal` base class **when
wolves arrive**, not before. The model gains `initial_wolves`, a `Wolves`
column, and wolves act after sheep in `step()`.

## Open questions

- Are the default parameters any good? Answered 2026-11-11 by running
  `run.py`. With the first defaults (`regrowth_time` 30) and `rng=42`, the
  sheep crashed from 98 to 8 by step 24, recovered to about 50 around steps
  120-140, and levelled off at about 25 (197 of 400 patches grown). Grass
  limited the sheep as intended, but the early crash was too deep for the
  student, so `regrowth_time` became 15 (see the parameter notes). With 15
  and `rng=42`: a low of 55 in the first 50 steps, then the sheep swing
  between about 65 and 90 and are at 89 at step 199 (120 patches grown).
  Over seeds 1-20: none die out, median early low 52, median settled level
  80, peak about 100. Pinned by `test_default_run_has_a_soft_early_crash`.
  Other defaults kept.
