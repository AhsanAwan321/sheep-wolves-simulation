---
status: done
opened: 2026-09-30
closed: 2026-11-04
commit: 800ab6b
---
# Pin down when eaten grass is edible again in the model

A patch counts its own steps, so grass eaten during model step 10 is edible
again at step 40 (with `regrowth_time=30`) only if, inside each model step,
sheep move and eat before the grass updates. Task 5 of the sheep-grass plan
sets that order in `SheepGrass.step()`, but no test checks it, so swapping the
two lines would pass every test.

Fixed 2026-11-04 in `800ab6b`: `test_sheep_step_before_grass_within_a_step` in `tests/test_model.py`. Committed failing first (`d1fb501`); before that, a dry run showed it fails when grass steps before sheep and passes otherwise.

**Done when:** a test in `tests/test_model.py` fails if the grass is updated
before the sheep within a step.
