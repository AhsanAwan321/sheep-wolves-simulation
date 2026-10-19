---
status: open
opened: 2026-10-18
closed:
commit:
---
# No test checks that a sheep eats on the cell it moved to

The spec says a sheep moves first, then eats the grass on its *new* cell.
Swapping the order in `Sheep.step()` in `predprey/agents.py` (eat, then move)
still passes all of `tests/test_sheep.py`. The tests either have grass on
every cell (`grown=True`) or on none (`grown=False`), so where the sheep eats
makes no difference. Found on 2026-10-18 by making that swap in a scratch copy
and running the tests.

A fix: grow grass only on the sheep's starting cell, step once, and assert
that the starting cell's grass is still grown and that the sheep got no
energy from it.

**Done when:** swapping move and eat in `Sheep.step()` makes a test in
`tests/test_sheep.py` fail.
