---
status: open
opened: 2026-11-04
closed:
commit:
---
# Non-integer regrowth_time or grass_energy gives an unclear error

Found by the Task 5 pre-review (2026-11-04): `SheepGrass(regrowth_time=1.5)`
and `SheepGrass(grass_energy=2.5)` fail inside `randint` with
`TypeError: 'float' object cannot be interpreted as an integer`, which doesn't
name the setting. The spec doesn't say whether these must be whole numbers.

Either the spec says both are integers and the model checks it with a clear
`ValueError` (like `regrowth_time < 1`, issue #6), or the model accepts floats.

**Done when:** the spec says which, and a test pins the behaviour.
