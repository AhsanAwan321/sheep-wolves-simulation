---
status: done
opened: 2026-11-04
closed: 2026-11-11
commit: 0b05f6b
---
# Non-integer regrowth_time or grass_energy gives an unclear error

Found by the Task 5 pre-review (2026-11-04): `SheepGrass(regrowth_time=1.5)`
and `SheepGrass(grass_energy=2.5)` fail inside `randint` with
`TypeError: 'float' object cannot be interpreted as an integer`, which doesn't
name the setting. The spec doesn't say whether these must be whole numbers.

Either the spec says both are integers and the model checks it with a clear
`ValueError` (like `regrowth_time < 1`, issue #6), or the model accepts floats.

Decided 2026-11-11 (student): **(a) integers only**; the sheep-grass spec says
so. Fixed in `0b05f6b`: `SheepGrass` checks both with `operator.index` and raises
`ValueError` naming the setting (`grass_energy must be an integer, not 2.5`).
Note: `3.0` crashed too before the fix (Python 3.12's `randint` refuses any
float), and numpy integers built; both stay that way. Tests in
`tests/test_model.py`: `test_non_integer_settings_are_rejected` (4 cases,
committed failing in `5aba96d`) and `test_numpy_integer_settings_still_build`
(2 cases; a scratch copy using `isinstance(value, int)` fails them).

**Done when:** the spec says which, and a test pins the behaviour.
