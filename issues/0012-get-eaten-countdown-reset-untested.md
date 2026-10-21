---
status: done
opened: 2026-10-18
closed: 2026-10-21
commit: cf13e7b
---
# No test can fail if get_eaten() stops resetting countdown

`test_eaten_grass_is_not_grown` asserts `countdown == regrowth_time` after
`get_eaten()`. But `make_world` in `tests/conftest.py` already starts every
patch with `countdown=regrowth_time`, so the assertion passes even when
`get_eaten()` never touches `countdown`. Removing that line from
`GrassPatch.get_eaten()` passes every test (checked 2026-10-18 in a scratch
copy).

There is no visible bug yet, because Task 5 also creates grown patches with
`countdown=regrowth_time`. Any change that lets a grown patch carry a
different countdown would break regrowth without a test noticing.

Fixed 2026-10-21: `test_eating_resets_a_countdown_that_differs_from_regrowth_time`
in `tests/test_grass.py` starts a grown patch at `countdown=99` with
`regrowth_time=5`. `a6f8c0e` committed it with the reset removed from
`get_eaten()`, and the test failed; `cf13e7b` put the reset back and it passes.

**Done when:** a test makes a grown patch whose `countdown` differs from
`regrowth_time`, eats it, and checks that it regrows `regrowth_time` steps
later. Removing the reset from `get_eaten()` then makes that test fail.
