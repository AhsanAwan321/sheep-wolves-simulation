---
status: done
opened: 2026-10-18
closed: 2026-10-21
commit: 3933b68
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

Fixed 2026-10-21: `test_sheep_eats_on_the_cell_it_moves_to` in
`tests/test_sheep.py`. `ae89727` committed it with `Sheep.step()` switched to
eat-then-move, and the test failed (`assert 8 == 4`); `3933b68` put move-then-eat
back and it passes.

**Done when:** swapping move and eat in `Sheep.step()` makes a test in
`tests/test_sheep.py` fail.
