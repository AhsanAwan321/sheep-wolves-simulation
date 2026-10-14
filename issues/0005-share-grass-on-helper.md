---
status: done
opened: 2026-09-30
closed: 2026-10-14
commit: 764b608
---
# Move the grass_on test helper into conftest

`tests/test_grass.py` defines `grass_on(cell)`, and Task 3 of the sheep-grass
plan pastes the same function into `tests/test_sheep.py`. Two copies will
drift.

Best done before that plan's Task 3, then Task 3 imports it instead.

Fixed in `764b608`: `grass_on` is a fixture in `tests/conftest.py`,
like `make_world`; tests ask for it as an argument. Task 3's plan uses it.

**Done when:** `grass_on` is defined once, in `tests/conftest.py`, and
`scripts/test` passes.
