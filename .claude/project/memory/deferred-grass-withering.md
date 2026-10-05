---
name: deferred-grass-withering
description: Parked idea — uneaten grown grass dies after a lifespan (~30-40 steps) and must regrow; student not keen, may revisit
metadata:
  type: project
---

On 2026-09-30 the student floated having untouched grown grass wither after
about 30-40 steps and regrow like eaten grass (a `grass_lifespan` setting and
an `age` counter on `GrassPatch`). They decided to leave it: "not too thrilled
about it but maybe we can come back to it".

**Why:** it is not in the approved spec
(`docs/superpowers/specs/2026-09-23-sheep-grass-model-design.md`), and it
lowers total food and risks synchronized die-offs.

**How to apply:** do not build it or bring it up unprompted. If the student
returns to it, treat it as a spec change (spec, then plan, then tests first),
best done after the plan's Task 6 so `run.py` can compare with and without.
`test_grown_grass_stays_grown` would need to change.

Tracked as issue `issues/0009-grass-withering.md` (status: parked) since
2026-10-05; see [[issue-tracker]].
