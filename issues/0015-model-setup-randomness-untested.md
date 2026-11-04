---
status: open
opened: 2026-11-04
closed:
commit:
---
# Random order, starting grass and starting sheep aren't tested

The pre-review of sheep-grass Task 5's model (2026-11-04) changed the planned
`SheepGrass` in a scratch copy and found these spec rules can break with every
test still passing:

- sheep act in a fixed order (`do` instead of `shuffle_do`);
- all grass starts grown, instead of about half;
- every ungrown patch starts with the same countdown (no staggering);
- every sheep starts with the same energy;
- every sheep starts on the same cell.

The spec's Testing section doesn't list these, so Task 5 isn't blocked, but a
regression in any of them would go unseen. Suggested tests, at a fixed seed:
grown fraction between 0.3 and 0.7; ungrown countdowns all in
`[1, regrowth_time]` and not all equal; more than one starting energy and more
than one starting cell; two steps step the sheep in different orders (record
`unique_id` in a patched `Sheep.step`).

**Done when:** each of the five changes above makes a test in
`tests/test_model.py` fail.
