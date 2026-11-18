# Wolves: a dramatic predator-prey cycle

**Date:** 2026-11-18
**Status:** implemented 2026-11-18 (approved the same day; the student chose the tuned wolf values)
**Builds on:** `docs/superpowers/specs/2026-09-23-sheep-grass-model-design.md`
(implemented 2026-11-11), whose *Extending to wolves* section this spec
fulfils.

## Intent

The project is an agent-based predator-prey simulation. Sheep and grass are
done: grass limits the sheep, and with `regrowth_time` 15 the sheep settle
around 75–85 on a 20×20 field. This spec adds the predator.

What the student wants to see is the classic **predator-prey cycle, and a
dramatic one**: sheep eat grass, wolves eat sheep, and the two populations
chase each other in big visible waves. The wolves boom, the sheep fall hard,
the hungry wolves crash, the sheep bounce back, and it repeats, with neither
species dying out. At the bottom of a sheep crash the wolves may come close to
the sheep count.

The student chose this shape (example B) from four real runs of a throwaway
experiment on 2026-11-11/18 (see *Evidence*). A calmer, balanced version was
considered and set aside: steadier, but "not much to watch". A browser view to
watch the cycle comes next, as its own project; big swings are what make that
worth watching.

**The story of a run (the student's choice):** the sheep have the field to
themselves first and settle; then a small group of wolves arrives and builds
up gradually by eating, rather than flooding in.

## Goals

1. Wolves that move, get hungry, eat sheep, starve and breed, following the
   same loop as sheep.
2. Wolves arrive after the sheep settle: a few of them, at a set step.
3. With the wolves run's settings (`WOLF_RUN`), runs show repeating big swings that last 500 steps (the
   three checks in *Success*), pinned by a test.
4. `python run.py` shows a `Wolves` column next to `Sheep` and `Grass`.
5. Everything that works today keeps working: the sheep-only model is still
   available and behaves exactly as now when there are no wolves.

## Non-goals

- The browser view (the next project).
- A calm, balanced cycle.
- Wolves eating grass, sheep fleeing wolves, wolves hunting at a distance,
  packs, ageing, or energy caps.
- Charts. `run.py` stays a printed table.

## Anti-goals (it fails even if the code works)

- The wolves boom once and die out (example A). That is the usual way the
  experiment went wrong: wolves overshoot, eat the sheep down to single digits,
  then starve.
- The sheep die out.
- The cycle test passes only because of one lucky seed.

## How a wolf behaves

`Wolf` is a `CellAgent` with `energy`. Each `step()`, in this order, exactly
like a sheep's:

1. **Move** to a random cell in its Moore neighbourhood.
2. **Lose** 1 energy.
3. **Eat**: if any sheep are on the new cell, eat one of them, chosen at
   random with the model's generator: the sheep is removed (`remove()`) and
   the wolf gains `wolf_gain` energy. One sheep per wolf per step.
4. **Die** if `energy <= 0`, and stop.
5. **Breed** with probability `wolf_reproduce`: halve own energy and create a
   cub on the same cell with the other half.

As with sheep: eating comes before the death check (a wolf on 1 energy that
finds a sheep survives); a starving wolf does not breed; a cub born during a
step does not act until the next one. If two wolves land on a cell with one
sheep, only the first to act eats.

A sheep eaten before its own turn in a step does not act that step (Mesa's
`shuffle_do` skips agents removed during the loop; checked in Mesa 3.5.1). Sheep
act before wolves in each step, so in practice this only matters for test
setups that step agents by hand.

**Shared code (decided in the sheep-grass spec):** the move → lose energy →
eat → die → breed loop moves into an `Animal` base class now that there are
two animals. `Sheep` keeps eating grass and reading `reproduce_chance`;
`Wolf` eats sheep and reads `wolf_reproduce`. The existing sheep tests must
pass unchanged; they guard the shared loop.

## The model

The existing `SheepGrass` model gains wolves. *(Claude's call: keep the class
name rather than rename it, so `run.py`, the tests and the plans don't churn;
a rename can come later.)*

**The model's defaults don't change (the student's decision, 2026-11-18).**
`SheepGrass()` with no settings stays exactly today's sheep-only model:
20×20, 100 sheep, `grass_energy` 4, `regrowth_time` 15, `reproduce_chance`
0.04, and **no wolves**. The wolves get their own named set of settings
instead (below), so the existing tests keep testing the sheep-only model
untouched.

**New parameters:**

| Parameter | Default | Meaning |
|---|---|---|
| `initial_wolves` | 0 | wolves that arrive (0 = the sheep-only model) |
| `wolves_arrive` | 50 | the step at which they arrive |
| `wolf_gain` | 12 | energy a wolf gains per sheep eaten |
| `wolf_reproduce` | 0.05 | a wolf's chance to breed each step |

**The wolves run:** a named set of settings, `WOLF_RUN` in
`predprey/model.py`, a plain dict passed as `SheepGrass(**WOLF_RUN, rng=…)`.
`run.py`, the cycle test and (later) the browser view all use it. Tuning
changes only this dict.

| Setting | Value | Why |
|---|---|---|
| `width`, `height` | 30, 30 | room for enough animals to survive each crash (the student approved the bigger field for example B) |
| `initial_sheep` | 225 | same space per sheep as on 20×20 with 100 |
| `initial_wolves` | 5 | 5 survived far more often than 15 in the experiment |
| `wolves_arrive` | 50 | the sheep settle first (the student's choice) |
| `wolf_gain` | 14 (tuned 2026-11-18; started at 12) | Mesa's 20 made wolves overshoot; the sweep picked 14 |
| `wolf_reproduce` | 0.06 (tuned 2026-11-18; started at Mesa's 0.05) | the sweep picked 0.06 |

The sheep and grass settings not listed take the model's defaults. Checked
2026-11-18 without wolves: 30×30 with 225 sheep behaves like 20×20 with 100,
scaled up (median early low 56% of the start, settles around 177, none of 20
seeds die out).

**Arrival:** steps are numbered from 0 (the first `step()` call is step 0,
and its row in the data table is row 0). At the start of step
`wolves_arrive`, before any animal acts, `initial_wolves` wolves are placed on
random cells with energy drawn from `[1, 2 * wolf_gain]`; they act in that
same step. Before then the `Wolves` column reads 0. `wolves_arrive=0` means
wolves are there from the first step.

**`step()`:** wolves arrive if it is time; all sheep act in random order; all
wolves act in random order; all grass advances; the data table records
`Sheep`, `Wolves`, `Grass` (in that column order).

**`running`:** `False` when no sheep are left (wolves cannot outlive them). A
run where the wolves die out keeps running as a sheep-only run.

**Settings checks:** `wolf_gain`, `initial_wolves` and `wolves_arrive` must be
integers (`operator.index`, as for `grass_energy`, issue #16), with
`wolf_gain` at least 1 and the other two at least 0; otherwise `ValueError`
naming the setting. `wolf_reproduce` is a probability like
`reproduce_chance` and is not checked, matching it.

**No wolves means no change:** with `initial_wolves=0` (the default), no
random draws are added, so a run gives exactly the same `Sheep` and `Grass`
columns as today's model with the same settings and seed, plus a `Wolves`
column of 0. The `Wolves` column is always there, so the table has the same
shape whatever the settings.

## Success: what "dramatic but lasting" means

Measured over 500 steps on one fixed list of 20 seeds (1–20), with
`WOLF_RUN`. A seed **passes** if all three hold:

1. **At least 2 wolf booms**, counted over the whole run by this rule
   *(Claude's call; it is the counter the experiment used)*:
   - While rising, track the highest wolf count so far (the peak). When the
     peak is at least 10 and the count falls below half of it, that is one
     boom; switch to falling.
   - While falling, track the lowest count so far (the trough). Only when the
     count climbs above `2 × trough + 5` does a new rise begin, with the peak
     starting from that count.

   So a small wobble doesn't count twice. Worked examples:
   `[2, 10, 4, 11, 5]` is **1** boom (after the fall to 4, 11 is not above
   2 × 4 + 5 = 13, so the dip to 5 isn't a second boom);
   `[0, 12, 5, 20, 9]` is **2** booms (12 → 5 is one; 20 is above 15, so a new
   rise starts, and 20 → 9 is the second).
2. **The sheep swing hard:** after the wolves arrive, the lowest sheep count
   is under half the highest.
3. **Both species are alive at step 500.**

**At least 15 of the 20 seeds must pass.** That is the test that pins the
tuned `WOLF_RUN` values. It allows some bad luck. Checked 2026-11-18 with the
experiment's code: the starting values in *The model* pass **16 of 20**, and
both species are alive at step 500 in all 20 (the 4 failures had 1 boom or a
sheep swing just short of half). So the bar is reachable without tuning, but
only just.

`python run.py` shows the 500-step `WOLF_RUN` at `rng=42` (the last 10 rows),
and that run must be one of the passing kind. `run.run(model, steps)` itself
is unchanged.

## Tuning

The `WOLF_RUN` values above already pass *Success*, by one seed (16 of 20 against
15). Tuning means looking for values of `wolf_gain`, `wolf_reproduce`,
`initial_wolves` and `wolves_arrive` that pass with more room, so a small
change elsewhere doesn't tip the test over; the grid stays 30×30. If nothing
does better, the starting values are kept. Tuning edits `WOLF_RUN` only, never
the model's defaults.

- A small sweep script, committed, tries combinations over the 20 seeds and
  prints a ranked table, so tuning is "find settings that pass", not
  eyeballing. Where it lives and how it's invoked is the builder's call; it is
  a tool, not part of `scripts/test`.
- The chosen values, and the sweep's numbers for them, are recorded in this
  spec when tuning is done.
- **If nothing on 30×30 passes, stop and show the student** the best results
  before changing anything else (a bigger grid, or a looser *Success*).

## Tests

Written test-first, with exact results from fixed seeds or hand-built worlds.

**Wolf behaviour** (hand-built worlds, like the sheep tests): a wolf only
moves to a neighbouring cell; loses 1 energy a step; eats a sheep on its cell
(the sheep is gone, the wolf gains `wolf_gain`); eats on the cell it moved to,
not the one it left; gains nothing with no sheep; eats only one sheep when
several are there; two wolves and one sheep, only the first eats; a wolf at 0
energy is removed; a wolf on 1 energy that finds a sheep survives; breeds at
`wolf_reproduce=1` (cub on the same cell, energy split equally), never at 0,
correctly in between (as issue #13's sheep test); a starving wolf doesn't
breed.

**Model:** wolves arrive at exactly `wolves_arrive`, in the stated number,
with energy in range; `Wolves` is 0 before that; columns are `Sheep`,
`Wolves`, `Grass`; sheep act before wolves; cubs wait a step; same seed gives
identical runs with wolves; `initial_wolves=0` gives exactly the sheep-only
columns; the settings checks raise `ValueError` naming the setting;
`running` is `False` once the sheep are gone.

**The cycle:** the *Success* check above.

**Existing tests stay as they are** (the student's decision): they test the
sheep-only model, whose defaults don't change. The one exception is
`test_data_table_has_one_row_per_step`, whose column list gains `Wolves`
(`["Sheep", "Wolves", "Grass"]`). A new test checks that `SheepGrass()` with
no settings gives the same `Sheep` and `Grass` columns as before wolves
existed, for a fixed seed.

**Run time:** the cycle check runs 20 runs of 500 steps on 30×30 (about 10–15
seconds). `scripts/test` should stay under about 30 seconds in all.

## Evidence (throwaway experiment, 2026-11-11 and 2026-11-18)

Not project code. Wolves as above, sheep and grass as today.

- Arrival time mattered less than numbers: 5 wolves left both species alive
  at step 300 in 14–16 of 20 seeds; 15 wolves in 8–9.
- The usual failure was wolf overshoot: wolves eat the sheep to single
  digits, then starve.
- Mesa's example wolf settings (`wolf_gain` 20, `wolf_reproduce` 0.05) on
  20×20 mostly gave one boom and a wolf die-out (example A).
- On 30×30 with 225 sheep, `wolf_gain` 12 and `wolf_reproduce` 0.05, 5 wolves
  arriving at step 50: all 8 seeds tried had both species alive at step 500,
  with an average of 2.25 wolf booms (example B: seed 36, three booms, sheep
  between 78 and 176, 14 wolves and 169 sheep at the end).
- The same settings over seeds 1–20 (2026-11-18), with the boom rule in
  *Success*: 16 of 20 pass all three checks; all 20 have both species alive at
  step 500; boom counts 1–3; the sheep's low after the wolves arrive is 66–106
  against highs of 172–212.

## Tuning result (2026-11-18)

`scripts/sweep-wolves` tried 24 combinations (`wolf_gain` 10/12/14/16,
`wolf_reproduce` 0.04/0.05/0.06, `initial_wolves` 5/10, arrival at step 50) on
seeds 1–20, then the best 5 on seeds 21–60 and `rng=42`:

| `wolf_gain` | `wolf_reproduce` | `initial_wolves` | seeds 1–20 | seeds 21–60 | `rng=42` |
|---|---|---|---|---|---|
| **14** | **0.06** | **5** | **20/20** | **37/40** | pass |
| 16 | 0.06 | 10 | 20/20 | 37/40 | pass |
| 16 | 0.05 | 10 | 19/20 | 34/40 | pass |
| 16 | 0.06 | 5 | 19/20 | 37/40 | pass |
| 12 | 0.06 | 5 | 17/20 | 29/40 | pass |
| 12 | 0.05 | 5 (starting values) | 10/20 | | |

The starting values passed only 10 of 20 in the built model (16 in the
experiment): the model draws a new wolf's energy before its cell, which
changes the random luck. That fragility is why tuning mattered.

**The margin is smaller than 20/20 suggests** (found by the final review,
2026-11-18). Small, unrelated changes to the random stream (1–7 extra draws
before the wolves are released, or drawing the cell before the energy) gave
15, 18, 20, 20, 16, 18, 19 and 19 of seeds 1–20. So about 90% of seeds pass
(matching 37 of 40 on seeds 21–60), and 15 of the 20 passing seeds have
exactly the minimum 2 booms, as does `rng=42`. A later change that adds a
random draw anywhere can move the cycle test to around 15, or occasionally
below, and the single-seed `rng=42` test fails for roughly 1 stream in 13.
**If either test fails just under the bar after a change that adds random
draws, re-run `scripts/sweep-wolves` before changing the model**: that is the
random luck moving, not the cycle breaking.

**The student chose `wolf_gain` 14, `wolf_reproduce` 0.06, 5 wolves:** the
wolves still come in slowly from a small group, and the swings repeat. The
runner-up (16, 0.06, 10 wolves) was more dramatic but the wolves flooded in
and the sheep fell from 170 to 51 within 75 steps of their arrival.

At `rng=42` with the chosen values (sheep/wolves every 25 steps from step 50):
170/5, 151/11, 178/17, 141/25, 131/22, 78/32, 72/30, 92/17, 120/20, 137/15,
134/24, 123/29, 103/36, 87/32, 105/24, 134/22, 133/27, 75/55; 2 booms, sheep
between 54 and 178 after the wolves arrive, wolves peaking at 56; 65 sheep and
35 wolves at step 499. Pinned by `test_wolf_run_cycles_dramatically_in_most_seeds`
and `test_example_wolf_run_is_a_dramatic_one`.

## Left to the builder

- File layout (where `Wolf` and `Animal` live, the sweep script's place).
- How the boom counter is written, as long as it gives the worked examples'
  answers in *Success*.
- The exact tuned wolf values, within *Tuning*.
