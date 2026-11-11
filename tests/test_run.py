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
