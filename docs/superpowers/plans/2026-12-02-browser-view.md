# Browser View Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** A browser page, started with `scripts/view`, that plays the wolves run on its grid (sheep and wolves moving, no grass) beside a sheep/wolf chart, with Play/Pause/Step/Reset and sliders for the starting counts.

**Architecture:** Mesa's own browser view (SolaraViz). `predprey/view.py` holds everything testable without a server: the portrayal function, the page's settings (two sliders, the rest of `WOLF_RUN`, seed 42), a model builder and the page factory. A two-line `app.py` is what `solara run` loads; `scripts/view` runs it on port 8765, which the dev container forwards.

**Tech Stack:** Python 3.12, Mesa 3.5.1 with its `rec` extra (Solara 1.66.5, matplotlib), pytest.

**Spec:** `docs/superpowers/specs/2026-12-02-browser-view-design.md`

## Progress

| | Task | Done | Commit |
|---|---|---|---|
| ⬜ | 1. Browser-view packages and the forwarded port | | |
| ⬜ | 2. `predprey/view.py`: what is drawn, and the page's settings | | |
| ⬜ | 3. `app.py` and `scripts/view`; the student checks the page | | |

**Keeping this up to date:** as for the wolves plan. Each task gets its own
working file when it starts (`docs/superpowers/plans/YYYY-MM-DD-browser-view-task-N.md`);
changes go into both files in the same commit; a task is ✅ (date, hash, in a
follow-up commit `Plan: mark browser view Task N done`) only when `scripts/test`
passes.

## Global Constraints

- Mesa stays pinned at **3.5.1**: `requirements.txt` line `mesa==3.5.1` becomes `mesa[rec]==3.5.1`.
- Port **8765**; `.devcontainer/devcontainer.json` gains `"forwardPorts": [8765]` and `"portsAttributes": {"8765": {"label": "Browser view"}}`. This touches **invariant 1**: read `.devcontainer/README.md` first, run `bash .devcontainer/verify.sh` after.
- The page always uses **seed 42** (`rng=42`), first load and every Reset.
- Drawing: wolf `tab:red`, `marker="s"`, size 45, `zorder` 3; sheep `tab:green`, `marker="o"`, size 25, `zorder` 2; grass `white`, `edgecolors="white"`, size 1, `zorder` 0. Return Mesa's `AgentPortrayalStyle` (from `mesa.visualization.components`), never a dict.
- Sliders (Mesa's `Slider(label, value, min, max, step)`): `initial_sheep` "Starting sheep" 225, 50–500, step 25; `initial_wolves` "Starting wolves" 5, 0–30, step 1.
- Chart: `Sheep` `tab:green`, `Wolves` `tab:red`; `Grass` not plotted.
- No change to `predprey/agents.py`, `predprey/model.py` or `run.py`; every existing test stays as it is.
- `scripts/test` under about 30 seconds.
- Commit `.claude/project/` and `.cc-history/` with each commit. Push to `main` only when the student says so.

## Review Focus

Inputs the spec implies but doesn't spell out; each has a test in the task named.

1. **Starting wolves slider at 0:** the sheep-only field, `Wolves` 0 throughout, no error. *(Task 2)*
2. **Slider extremes** (50 sheep with 30 wolves; 500 sheep with 0 or 30 wolves): the model builds and runs 100 steps. *(Task 2)*
3. **Reset with unchanged sliders:** replays the identical run, and it is the `run.py` example. *(Task 2)*
4. **The grid drawn mid-run, after wolves arrive:** every wolf and every sheep reaches the figure. *(Task 2)*

## Found while planning (2026-12-02)

Dry-run outside the repository, in a separate Python with `mesa[rec]==3.5.1`:
the 12 view tests pass and the whole suite is 127 passed in about 19 s. Drawing
wolves as circles fails `test_wolf_is_a_red_square_on_top` and
`test_every_wolf_and_sheep_is_actually_drawn`; leaving `rng` out of the page's
settings fails the three seed tests.

## File Structure

| File | Responsibility |
|---|---|
| `requirements.txt` | Modify: `mesa[rec]==3.5.1` |
| `.devcontainer/devcontainer.json` | Modify: forward and label port 8765 |
| `predprey/view.py` | Create: `portray`, `model_params`, `build_model`, `make_page`, `SEED` |
| `app.py` | Create: `page = make_page()` for `solara run` |
| `scripts/view` | Create: start the page on port 8765 |
| `tests/test_environment.py` | Modify: the browser-view packages are installed |
| `tests/test_view.py` | Create: drawing, settings, page |

---

### Task 1: Browser-view packages and the forwarded port

**Files:**
- Modify: `requirements.txt`, `.devcontainer/devcontainer.json`
- Test: `tests/test_environment.py` (append)

**Interfaces:**
- Produces: `solara` and `mesa.visualization.SolaraViz` importable in the container and in CI; port 8765 forwarded and labelled "Browser view".

- [ ] **Step 1: Write the failing test** — `test_browser_view_packages_are_installed`: `import solara` and `from mesa.visualization import SolaraViz` succeed, and `mesa.__version__ == "3.5.1"`.

- [ ] **Step 2: Run it to confirm it fails** — `python -m pytest tests/test_environment.py -q` → 1 failed (`No module named 'solara'`).

- [ ] **Step 3: Change `requirements.txt`** (`mesa==3.5.1` → `mesa[rec]==3.5.1`; extend its comment: the `rec` extra is Mesa's browser view) and run `python -m pip install -r requirements.txt` in the running container.

- [ ] **Step 4: Forward the port.** Read `.devcontainer/README.md`; add `forwardPorts` and `portsAttributes` per *Global Constraints*, with a comment that it serves `scripts/view` and is honoured by Codespaces and Dev Containers alike (invariant 1). Run `bash .devcontainer/verify.sh` → all checks pass.

- [ ] **Step 5: Run everything** — `scripts/test` → 116 passed. Commit — `Install Mesa's browser view and forward port 8765`.

---

### Task 2: `predprey/view.py`: what is drawn, and the page's settings

**Files:**
- Create: `predprey/view.py`
- Test: `tests/test_view.py` (create; it sets `matplotlib.use("Agg")` before other imports)

**Interfaces:**
- Consumes: `Sheep`, `Wolf`, `GrassPatch`, `SheepGrass`, `WOLF_RUN`; `run.run`.
- Produces:
  - `SEED = 42`.
  - `portray(agent) -> AgentPortrayalStyle`, per *Global Constraints*.
  - `model_params() -> dict`: a fresh dict each call: the two `Slider`s under `initial_sheep` and `initial_wolves`, every other `WOLF_RUN` entry as a fixed value, and `"rng": SEED`.
  - `build_model(params: dict) -> SheepGrass`: `SheepGrass` from those params, a `Slider` contributing its `.value` (what SolaraViz's Reset does).
  - `make_page()`: `SolaraViz(build_model(model_params()), components=[make_space_component(portray), make_plot_component({"Sheep": "tab:green", "Wolves": "tab:red"})], model_params=model_params(), name="Sheep and wolves")`.

- [ ] **Step 1: Write the failing tests** in `tests/test_view.py`:

| Test | Assertions |
|---|---|
| `test_wolf_is_a_red_square_on_top` | for a wolf (`SheepGrass(**dict(WOLF_RUN, wolves_arrive=0), rng=1)`, one step): `(color, marker, zorder) == ("tab:red", "s", 3)` |
| `test_sheep_is_a_green_circle_under_wolves` | `("tab:green", "o", 2)` |
| `test_grass_is_hidden_under_everything` | `(color, edgecolors, size, zorder) == ("white", "white", 1, 0)` |
| `test_every_wolf_and_sheep_is_actually_drawn` | `SheepGrass(**WOLF_RUN, rng=42)`, 100 steps; `draw_space(model.grid, portray, ax=Figure().add_subplot())`; counting face colours in `ax.collections` (rounded to 3 places, against `to_rgba`): red markers == number of wolves (> 0), green == number of sheep |
| `test_sliders_for_starting_sheep_and_wolves` | both are `Slider`; `(label, value, min, max, step)` as in *Global Constraints* |
| `test_page_settings_at_slider_defaults_are_the_wolves_run_with_seed_42` | the params with each `Slider` replaced by its `.value` == `{**WOLF_RUN, "rng": 42}` |
| `test_built_model_uses_the_slider_values` | sliders set to 100 sheep, 0 wolves → `build_model` has 100 sheep and `initial_wolves == 0` |
| `test_page_plays_the_run_py_example_every_time` | two `build_model(model_params())` runs of 80 steps give equal tables, equal to `run(SheepGrass(**WOLF_RUN, rng=42), 80)` |
| `test_page_builds_with_one_grid_and_one_chart` | `make_page()`'s `kwargs["components"]` has 2 entries; `kwargs["model_params"]` has `initial_sheep`, `initial_wolves`, `rng` |
| `test_zero_starting_wolves_gives_the_sheep_only_field` | wolves slider 0, 80 steps: `Wolves` column all 0 |
| `test_slider_extremes_build_and_run` | (50, 30), (500, 0), (500, 30): each builds and runs 100 steps (100 rows) |

- [ ] **Step 2: Run them to confirm they fail** — `python -m pytest tests/test_view.py -q` → collection fails (`No module named 'predprey.view'`).

- [ ] **Step 3: Implement `predprey/view.py`** per the Interfaces block.

- [ ] **Step 4: Run everything** — `python -m pytest tests/test_view.py -q` → 11 passed; `scripts/test` → 127 passed, under about 30 s.

- [ ] **Step 5: Commit** — `Add predprey/view.py: drawing and settings for the browser view`.

---

### Task 3: `app.py` and `scripts/view`; the student checks the page

**Files:**
- Create: `app.py`, `scripts/view`
- Test: `tests/test_view.py` (append)

**Interfaces:**
- Consumes: `make_page()` (Task 2).
- Produces: `app.page`; `scripts/view` (executable bash, `set -euo pipefail`, `cd` to the repository root like `scripts/test`) runs `python -m solara run app.py --host 0.0.0.0 --port 8765` after printing: the page is on port 8765; open it from VS Code's *Ports* tab ("Browser view"); Ctrl+C stops it.

- [ ] **Step 1: Write the failing test** — `test_app_module_has_the_page`: `import app`; `app.page is not None`. Run → fails (`No module named 'app'`).

- [ ] **Step 2: Create `app.py`** (`page = make_page()`, with a one-line docstring saying `solara run` loads it) **and `scripts/view`** (`chmod +x`).

- [ ] **Step 3: Run everything** — `scripts/test` → 128 passed.

- [ ] **Step 4: Start it and check it answers** — run `scripts/view` in the background; `curl -s -o /dev/null -w "%{http_code}" http://localhost:8765/` → `200`.

- [ ] **Step 5: The student checks the page.** They open it from the *Ports* tab and confirm: green circles and red squares (wolves from step 50), no grass dots covering the field, the chart's two lines, Play/Pause/Reset, and that a slider change takes effect on Reset. Stop the server afterwards.

- [ ] **Step 6: Commit** — `Add app.py and scripts/view: the browser view on port 8765`. Then mark the spec implemented. Ask the student before pushing; after the push, check CI (it now installs the browser-view packages too).
