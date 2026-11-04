---
status: done
opened: 2026-10-28
closed: 2026-11-04
commit: 800ab6b
---
# No test checks that a lamb waits a step before acting

The spec says a lamb born during a step does not act until the next step. The
code relies on Mesa: `agents_by_type[Sheep].shuffle_do("step")` copies the list
of sheep before looping (checked in Mesa 3.5.1's `agentset.py` by the Task 4
review on 2026-10-28), so lambs added mid-loop aren't in it. No test pins this,
so a change to the model loop (or to Mesa) could let lambs move, eat and breed
in their birth step without anything failing.

Belongs to sheep-grass Task 5 (`SheepGrass.step()`). A fix: one sheep,
`reproduce_chance=1`, no grass; after one `model.step()` there are exactly 2
sheep, not more.

Fixed 2026-11-04 in `800ab6b`: `test_lamb_does_not_act_in_the_step_it_is_born` in `tests/test_model.py` (2 sheep with 4.5 energy each after one step). Committed failing first (`d1fb501`); a dry run showed it fails when lambs step in their birth step.

**Done when:** a test in `tests/test_model.py` fails if lambs born during
`model.step()` also step in it.
