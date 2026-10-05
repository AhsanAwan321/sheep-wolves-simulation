---
status: parked
opened: 2026-09-30
closed:
commit:
---
# Grass withering

Idea from 2026-09-30: grown grass that nobody eats dies after a lifespan of
about 30–40 steps and has to regrow like eaten grass (a `grass_lifespan`
setting and an `age` counter on `GrassPatch`).

Parked because it isn't in the sheep-grass spec, it lowers the total food, and
it risks the whole field dying back at once.

Revisit after Task 6 of the sheep-grass plan, so `run.py` can compare runs
with and without it. If built, it is a spec change first, and
`test_grown_grass_stays_grown` would have to change.

**Done when:** we decide to build it (reopen it) or to drop it.
