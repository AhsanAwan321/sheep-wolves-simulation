---
status: done
opened: 2026-10-05
closed: 2026-11-04
commit: 800ab6b
---
# regrowth_time=0 still takes one step to regrow

`GrassPatch.get_eaten()` sets `countdown` to `regrowth_time`, and grass only
regrows inside `step()`. With `regrowth_time=0`, eaten grass is still not
grown until its next step, so 0 behaves like 1. No test covers it.

Either that is fine (and the spec should say regrowth takes at least one
step), or `get_eaten()` should leave the grass grown when `regrowth_time` is 0.

Found 2026-11-04, while dry-running sheep-grass Task 5: the planned
`SheepGrass` gives ungrown patches a starting countdown of
`randint(1, regrowth_time)`, so `SheepGrass(regrowth_time=0)` raises
`ValueError: empty range in randrange(1, 1)` while being built. So the
decision here also decides what the model does with 0 (reject it with a clear
message, or handle it).

Decided 2026-11-04 (student): **(a) regrowth always takes at least one step.**
`regrowth_time` below 1 is not a valid setting; `SheepGrass` raises
`ValueError` for it, and the sheep-grass spec says so. The test is therefore
`test_regrowth_time_below_one_is_rejected` in `tests/test_model.py` (sheep-grass
Task 5), not in `tests/test_grass.py` as first written: the model is where the
setting comes in.

Fixed 2026-11-04 in `800ab6b`: `SheepGrass` raises `ValueError` for `regrowth_time < 1`; `test_regrowth_time_below_one_is_rejected` was committed failing first (`d1fb501`) and passes now.

**Done when:** the intended behaviour is written in the sheep-grass spec and a
test pins it (`test_regrowth_time_below_one_is_rejected` in
`tests/test_model.py`; first written as `tests/test_grass.py`, changed by the
decision above).
