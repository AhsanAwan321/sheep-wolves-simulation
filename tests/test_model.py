import pytest

from predprey.agents import GrassPatch, Sheep
from predprey.model import SheepGrass, count_grown_grass, count_sheep


def test_construction_places_sheep_and_one_grass_per_cell():
    model = SheepGrass(width=5, height=4, initial_sheep=7, rng=1)
    assert count_sheep(model) == 7
    assert len(model.agents_by_type[GrassPatch]) == 20
    for cell in model.grid.all_cells:
        assert sum(isinstance(a, GrassPatch) for a in cell.agents) == 1


def test_starting_energy_is_between_1_and_twice_grass_energy():
    model = SheepGrass(initial_sheep=50, grass_energy=4, rng=1)
    assert all(1 <= s.energy <= 8 for s in model.agents_by_type[Sheep])


def test_zero_grass_energy_still_builds_with_energy_one():
    model = SheepGrass(initial_sheep=10, grass_energy=0, rng=1)
    assert all(s.energy == 1 for s in model.agents_by_type[Sheep])


def test_data_table_has_one_row_per_step():
    model = SheepGrass(rng=1)
    for _ in range(5):
        model.step()
    table = model.datacollector.get_model_vars_dataframe()
    assert len(table) == 5
    assert list(table.columns) == ["Sheep", "Grass"]


def test_grass_column_counts_grown_patches():
    model = SheepGrass(rng=1)
    model.step()
    table = model.datacollector.get_model_vars_dataframe()
    assert table["Grass"].iloc[-1] == count_grown_grass(model)


def test_same_rng_gives_identical_runs():
    def run(rng):
        model = SheepGrass(rng=rng)
        for _ in range(30):
            model.step()
        return model.datacollector.get_model_vars_dataframe()

    assert run(1).equals(run(1))
    assert not run(1).equals(run(2))


def test_no_sheep_at_start_is_not_running_and_can_still_step():
    model = SheepGrass(initial_sheep=0, rng=1)
    assert model.running is False
    model.step()
    assert model.datacollector.get_model_vars_dataframe()["Sheep"].iloc[-1] == 0


def test_model_stops_running_when_all_sheep_die_and_can_still_step():
    # No regrowth within the run and nothing to eat: everyone starves.
    model = SheepGrass(initial_sheep=10, grass_energy=0, reproduce_chance=0.0, rng=1)
    model.step()
    assert count_sheep(model) == 0
    assert model.running is False
    model.step()
    assert model.datacollector.get_model_vars_dataframe()["Sheep"].tolist() == [0, 0]


def test_sheep_step_before_grass_within_a_step():
    # Issue #7. One sheep on a 3x3 world where every patch is bare but due to
    # regrow this step. Sheep first: it finds no grass (energy 10 - 1 = 9),
    # then the grass regrows. Grass first would let it eat (9 + 4 = 13).
    model = SheepGrass(width=3, height=3, initial_sheep=1, grass_energy=4,
                       reproduce_chance=0.0, rng=1)
    for grass in model.agents_by_type[GrassPatch]:
        grass.fully_grown = False
        grass.countdown = 1
    (sheep,) = model.agents_by_type[Sheep]
    sheep.energy = 10
    model.step()
    assert sheep.energy == 9
    assert count_grown_grass(model) == 9


def test_lamb_does_not_act_in_the_step_it_is_born():
    # Issue #14. One sheep that always reproduces, no grass to eat. After one
    # step there are exactly 2 sheep with 4.5 energy each: the lamb did not
    # move, lose energy or reproduce in its birth step.
    model = SheepGrass(width=3, height=3, initial_sheep=1, reproduce_chance=1.0, rng=1)
    for grass in model.agents_by_type[GrassPatch]:
        grass.fully_grown = False
        grass.countdown = 1000
    (sheep,) = model.agents_by_type[Sheep]
    sheep.energy = 10
    model.step()
    flock = list(model.agents_by_type[Sheep])
    assert len(flock) == 2
    assert [s.energy for s in flock] == [4.5, 4.5]


def test_regrowth_time_below_one_is_rejected():
    # Issue #6: regrowth always takes at least one step, so 0 is not a valid
    # setting (it would also crash in randint(1, 0) below).
    with pytest.raises(ValueError, match="regrowth_time"):
        SheepGrass(regrowth_time=0, rng=1)
