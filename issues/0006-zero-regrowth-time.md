---
status: open
opened: 2026-10-05
closed:
commit:
---
# regrowth_time=0 still takes one step to regrow

`GrassPatch.get_eaten()` sets `countdown` to `regrowth_time`, and grass only
regrows inside `step()`. With `regrowth_time=0`, eaten grass is still not
grown until its next step, so 0 behaves like 1. No test covers it.

Either that is fine (and the spec should say regrowth takes at least one
step), or `get_eaten()` should leave the grass grown when `regrowth_time` is 0.

**Done when:** the intended behaviour is written in the sheep-grass spec and a
test in `tests/test_grass.py` pins it.
