---
status: done
opened: 2026-09-23
closed: 2026-09-30
commit: 27acdfa
---
# Mesa 3.5 deprecates seed=; use rng=

Found while checking the plan's code against the Mesa 3.5.1 source:
`Model(seed=...)` still works but is deprecated in favour of `rng=`. An
integer `rng` gives reproducible runs.

The plan used `rng=` from the start; `27acdfa` brought the spec in line.

**Done when:** the spec, the plan and the code use `rng=` everywhere.
