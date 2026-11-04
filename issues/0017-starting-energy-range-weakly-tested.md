---
status: open
opened: 2026-11-04
closed:
commit:
---
# Starting energy could be drawn from too narrow a range

Found by the Task 5 final review (2026-11-04).
`test_starting_energy_is_between_1_and_twice_grass_energy` only checks that
energies stay within `[1, 2 * grass_energy]`, and
`test_sheep_start_with_varied_energy_and_places` only checks they aren't all
equal. Drawing from a narrower range, for example `randint(1, 2)`, passes both,
though the spec says `[1, 2 * grass_energy]`.

A fix: with 50 or more sheep at a fixed seed and `grass_energy=4`, check that
some sheep start above 4 (the top half of the range) as well as at or below it.

**Done when:** changing the draw in `SheepGrass.__init__` to `randint(1, 2)`
makes a test in `tests/test_model.py` fail.
