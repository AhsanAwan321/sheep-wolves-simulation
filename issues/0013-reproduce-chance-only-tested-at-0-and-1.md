---
status: open
opened: 2026-10-28
closed:
commit:
---
# reproduce_chance is only tested at 0 and 1

The Task 4 tests in `tests/test_sheep.py` set `reproduce_chance` to 1.0 or
0.0. At those two values `random() < chance` and many wrong versions (for
example `random() < 1 - chance`, or a hard-coded chance) behave the same, so
a bug in how the chance is used would pass every test. The model's default is
0.04. Found by the Task 4 review on 2026-10-28.

A fix: with a fixed seed, step many single sheep at `reproduce_chance=0.5`
(or the default 0.04) and check the number of lambs falls in a wide range
around the expected count.

**Done when:** replacing `random() < reproduce_chance` with
`random() < 1 - reproduce_chance` in `Sheep.step()` makes a test fail.
