# Browser view: watch the sheep and wolves

**Date:** 2026-12-02
**Status:** approved 2026-12-02 ("I think everything looks good so far"; Claude's calls 1–4 included)
**Builds on:** `2026-11-18-wolves-design.md` (implemented), and the sheep-grass
spec's out-of-scope note "Browser visualization (`mesa[rec]` / Solara,
forwarded port)".

## Intent

The model now produces a dramatic predator-prey cycle, but the only way to see
it is a printed table. The student wants to *watch* it, and to show it to their
professor: the field itself with the animals moving on it, and the two
populations rising and falling.

What the student described:

- **The grid** of the wolves run, with each sheep and each wolf as a piece on
  its cell, moving as the run steps. **Grass is not drawn**; it still exists in
  the model and feeds the sheep.
- **A chart** of sheep and wolf counts over time, two lines growing as the run
  plays, to "show the difference of sheep and wolves".
- **The run plays by itself** at the click of a button, and **stops whenever
  they want**.
- **Sliders for the starting counts:** how many sheep and how many wolves a run
  starts with. Everything else stays at the wolves run's settings.
- **Built with Mesa's own browser view** (SolaraViz), the student's choice.

## Goals

1. `scripts/view` starts the browser view; the page opens from VS Code's
   *Ports* tab (port 8765), in Codespaces and in local Docker.
2. The page shows the 30×30 grid (sheep as green circles, wolves as red
   squares, no grass) and a line chart of `Sheep` (green) and `Wolves` (red).
3. Mesa's own controls: **Play**, **Pause**, **Step**, **Reset**.
4. Two sliders, *Starting sheep* and *Starting wolves*; their values take effect
   on **Reset**.
5. Nothing in the model changes, and `python run.py` and every existing test
   keep working.

## Non-goals

- Sliders for anything else (wolf energy, breeding, arrival step, grid size).
- Drawing grass.
- A custom web page, styling or theming beyond Mesa's defaults.
- Hosting it anywhere outside the dev container.
- Recording or exporting animations.

## Anti-goals (it fails even if it runs)

- **Wolves that aren't visible.** Found while checking feasibility: with Mesa
  3.5.1's drawing, wolves drawn with the same marker shape as sheep do not
  appear at all (16 wolves on the field, 0 drawn). This must be impossible to
  reintroduce silently.
- Grass drawn over the field so the animals can't be told apart (also found
  while checking: the first try drew a blue dot on every cell).
- A view that shows a different model from the one the tests check.

## What it shows

**The model:** `SheepGrass(**WOLF_RUN, rng=42)`, the same wolves run as
`python run.py` (checked to be a dramatic one by
`test_example_wolf_run_is_a_dramatic_one`), with `initial_sheep` and
`initial_wolves` taken from the sliders.

**Always seed 42 (the student's choice, 2026-12-02):** the first page load *and
every Reset* build the model with `rng=42`, so the page always plays a known
run, safe for a demo. `rng=42` is passed to SolaraViz as a fixed parameter;
without it, Mesa 3.5.1's Reset rebuilds the model with no seed (found by the
builder check), so the first load and later Resets would differ. The cost,
accepted: Reset with unchanged sliders replays the identical run; moving a
slider gives a different one. A seed slider is a possible later addition.

**The grid:** Mesa's matplotlib space component
(`make_space_component(portray)`), with one portrayal function used for every
agent, returning Mesa's `AgentPortrayalStyle` (returning a dict is deprecated in
Mesa 3.5 and will stop working in Mesa 4):

| Agent | Drawn as |
|---|---|
| `Wolf` | red (`tab:red`) **square** (`marker="s"`), size 45, on top (`zorder` 3) |
| `Sheep` | green (`tab:green`) circle, size 25 (`zorder` 2) |
| `GrassPatch` | effectively invisible: white, white edge, size 1, underneath (`zorder` 0) |

Mesa draws every agent, including the 900 grass patches; there is no
"don't draw" option, so grass is drawn invisibly. The wolf's different marker
is what makes wolves show (see *Anti-goals*).

**The chart:** `make_plot_component({"Sheep": "tab:green", "Wolves": "tab:red"})`
from the model's data table. The `Grass` column is not plotted.

**The controls:** SolaraViz's own Play/Pause/Step/Reset, at its default speed.

**The sliders** (Mesa's `Slider`):

| Slider | Default | Range | Step |
|---|---|---|---|
| Starting sheep (`initial_sheep`) | 225 | 50–500 | 25 |
| Starting wolves (`initial_wolves`) | 5 | 0–30 | 1 |

The other `WOLF_RUN` settings, and `rng=42`, are passed to SolaraViz as fixed
parameters, so **Reset** builds `SheepGrass` with the sliders' values, the rest
of `WOLF_RUN`, and seed 42. Moving a slider does nothing until Reset (checked
in Mesa 3.5.1). Starting wolves at 0 gives the sheep-only field.

## Running it

- **`scripts/view`** (executable) runs `solara run` on the view module, on
  host `0.0.0.0`, port **8765**, and prints how to open it (the *Ports* tab).
  It runs until Ctrl+C.
- **Where the view lives:** `predprey/view.py` holds the portrayal function,
  the slider settings and a function that builds the page; a small top-level
  `app.py` is what `solara run` loads. *(Claude's call: keeps the testable parts
  importable without starting a server.)*

## Environment (invariant 1 touched; why it's safe)

- **`requirements.txt`:** `mesa==3.5.1` becomes `mesa[rec]==3.5.1`, Mesa's own
  extra for its browser view. Mesa stays pinned at 3.5.1. Checked 2026-12-02 in
  a separate Python: it installs Solara 1.66.5, matplotlib and altair, 88
  packages in all (13 today). CI installs the same file, so it gets slower to
  set up but tests the view too.
- **`.devcontainer/devcontainer.json`:** `"forwardPorts": [8765]` with a
  `portsAttributes` label "Browser view". This touches **invariant 1** (one
  `devcontainer.json` for Codespaces and local Docker). It is safe: both
  Codespaces and VS Code Dev Containers honour `forwardPorts`, it uses no host
  path, mount or `${localEnv}`, and `.devcontainer/README.md` lists ports as a
  normal change. In Codespaces the port was forwarded even without it on
  2026-12-02; the entry makes local Docker do the same and labels it.
- **A container rebuild** installs the new packages through `post-create.sh`.
  Until then, `python -m pip install -r requirements.txt` installs them in the
  running container. Run `bash .devcontainer/verify.sh` after the change.
- A Solara warning about the Codespaces proxy's origin header appeared in the
  server log on 2026-12-02; the page worked regardless. Not a goal to silence it.

## Tests

The page itself is checked by the student in a browser; everything it is made
of is tested without one.

- **Portrayal:** wolf → red square, sheep → green circle, grass → white, size
  1, under both.
- **Wolves are actually drawn** (the anti-goal): build `SheepGrass(**WOLF_RUN,
  rng=42)`, step 100, draw the grid with Mesa's `draw_space` and the view's
  portrayal into a matplotlib figure, and count the red markers in the drawn
  collections: it equals the number of wolves (16 at that point on
  2026-12-02). Likewise the green markers equal the number of sheep. This test
  fails if wolves and sheep share a marker.
- **Sliders:** the two sliders exist with the defaults and ranges above; the
  page's parameters, with the sliders at their defaults, equal `WOLF_RUN`
  plus `rng=42`; building `SheepGrass` from them (as Reset does) gives a model
  with those sheep and wolf counts, and the same run every time; at the
  default slider values that run equals `run.run(SheepGrass(**WOLF_RUN,
  rng=42), …)`.
- **The page builds:** importing `app.py` and building the page raises nothing
  and gives one space and one plot component.
- `scripts/test` keeps running every existing test, and stays under about 30
  seconds.

## Evidence (throwaway check, 2026-12-02)

A throwaway version ran in a separate Python with `mesa[rec]==3.5.1`. The
Solara server answered on port 8765 (HTTP 200); Codespaces forwarded the port
and the student opened the page, pressed Play, and saw the red wolves among
the sheep. The invisible-wolf and visible-grass problems were found and fixed
there, as described above.

## Left to the builder

- The exact layout of `predprey/view.py` and `app.py`, and `scripts/view`'s
  messages.
- How the page-building test inspects the SolaraViz object.
