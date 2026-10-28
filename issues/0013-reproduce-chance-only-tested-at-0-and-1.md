---
status: done
opened: 2026-10-28
closed: 2026-10-28
commit: a1674cc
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

Fixed 2026-10-28: `test_reproduce_chance_between_0_and_1_is_used_as_given` in
`tests/test_sheep.py` runs 500 one-step trials at chance 0.2 and expects 60–140
lambs. `1da5825` committed it with the chance used as on/off, and it failed
(500 lambs); `a1674cc` restored the formula and it passes.

**Done when:** using `reproduce_chance` as on/off in `Sheep.step()` makes a
test fail.
