---
status: open
opened: 2026-11-18
closed:
commit:
---
# The cycle check's "after the wolves arrive" part is untested

Found by the wolves final review (2026-11-18). `passes_cycle_checks` in
`predprey/cycle.py` compares the sheep low and high only from step
`wolves_arrive` on. Every unit test in `tests/test_cycle.py` uses
`wolves_arrive=0`, so changing `sheep[wolves_arrive:]` to `sheep` passes every
test. That change would count the 225 starting sheep and make the swing check
easier to pass.

**Done when:** a test with `wolves_arrive` above 0, where only the sheep before
the wolves arrive are high, expects `False`, and fails with the slice removed.
