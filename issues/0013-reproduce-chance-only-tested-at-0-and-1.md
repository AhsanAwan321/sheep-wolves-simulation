---
status: open
opened: 2026-10-28
closed:
commit:
---
# reproduce_chance is only tested at 0 and 1

The Task 4 tests in `tests/test_sheep.py` set `reproduce_chance` to 1.0 or
0.0. A bug that is right at both ends but wrong in between passes every test:
for example using the chance as on/off (`if self.model.reproduce_chance:`),
which makes every sheep reproduce every step at the default 0.04. Found by the
Task 4 review on 2026-10-28.

Correction (2026-10-28): this issue first gave `random() < 1 - chance` as the
example. That one is already caught: it swaps the two ends (chance 0 means
always), so the chance-0 and chance-1 tests fail. Checked by making the change.

A fix: with a fixed seed, step many single sheep at a chance strictly between
0 and 1 (not 0.5) and check the number of lambs falls in a wide range around
the expected count.

**Done when:** using `reproduce_chance` as on/off in `Sheep.step()` makes a
test fail.
