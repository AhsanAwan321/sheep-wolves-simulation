from predprey.model import SheepGrass
from run import run


def test_run_returns_one_row_per_step():
    table = run(SheepGrass(rng=1), steps=10)
    assert len(table) == 10


def test_run_stops_early_when_sheep_die_out():
    model = SheepGrass(initial_sheep=10, grass_energy=0, reproduce_chance=0.0, rng=1)
    table = run(model, steps=100)
    assert len(table) == 1


def test_grass_keeps_sheep_alive_but_limited():
    table = run(SheepGrass(rng=42), steps=200)
    assert len(table) == 200, "sheep died out before step 200"
    assert table["Sheep"].iloc[-1] > 0
    assert table["Sheep"].max() <= 1000


def test_default_run_has_a_soft_early_crash():
    # Decided 2026-11-11: regrowth_time defaults to 15, not 30, so the
    # starting sheep don't crash to a handful before the grass comes back
    # (30 gave a low of 8 at rng=42; 15 gives 55). Wolves, added later, will
    # pull the population down further, so the sheep need the headroom.
    table = run(SheepGrass(rng=42), steps=50)
    assert table["Sheep"].min() >= 40, table["Sheep"].min()


def test_example_wolf_run_is_a_dramatic_one():
    # rng=42 passes with exactly the minimum 2 booms; a change to the random
    # stream can tip it (wolves spec, Tuning result). Re-run
    # scripts/sweep-wolves before changing the model.
    from predprey.cycle import passes_cycle_checks
    from predprey.model import WOLF_RUN

    table = run(SheepGrass(**WOLF_RUN, rng=42), steps=500)
    assert passes_cycle_checks(table, WOLF_RUN["wolves_arrive"])
