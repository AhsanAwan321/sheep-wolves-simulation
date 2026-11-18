import pytest

from predprey.agents import GrassPatch, Sheep, Wolf
from predprey.model import WOLF_RUN, SheepGrass, count_grown_grass, count_sheep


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
    assert list(table.columns) == ["Sheep", "Wolves", "Grass"]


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


def test_about_half_the_grass_starts_grown():
    # Issue #15. 400 patches, each grown with chance 0.5.
    model = SheepGrass(rng=1)
    assert 120 <= count_grown_grass(model) <= 280


def test_ungrown_grass_starts_with_staggered_countdowns():
    # Issue #15. So the field doesn't all regrow on the same step.
    model = SheepGrass(regrowth_time=30, rng=1)
    countdowns = [g.countdown for g in model.agents_by_type[GrassPatch] if not g.fully_grown]
    assert all(1 <= c <= 30 for c in countdowns)
    assert len(set(countdowns)) > 1


def test_sheep_start_with_varied_energy_and_places():
    # Issue #15. Energy is drawn at random and sheep go on random cells.
    model = SheepGrass(initial_sheep=50, rng=1)
    flock = list(model.agents_by_type[Sheep])
    assert len({s.energy for s in flock}) > 1
    assert len({s.cell for s in flock}) > 1


def test_sheep_act_in_a_new_random_order_each_step(monkeypatch):
    # Issue #15. Record which sheep steps when, over two model steps, and
    # compare the order of the sheep that took part in both.
    order = []
    original_step = Sheep.step

    def recording_step(self):
        order.append(self.unique_id)
        original_step(self)

    monkeypatch.setattr(Sheep, "step", recording_step)
    model = SheepGrass(initial_sheep=20, reproduce_chance=0.0, rng=1)
    model.step()
    first, order[:] = order[:], []
    model.step()
    second = order
    both = set(first) & set(second)
    assert len(both) > 1
    assert [u for u in first if u in both] != [u for u in second if u in both]


@pytest.mark.parametrize("setting", ["regrowth_time", "grass_energy"])
@pytest.mark.parametrize("value", [2.5, 3.0])
def test_non_integer_settings_are_rejected(setting, value):
    # Issue #16: both are counts. Without a check, randint raises a TypeError
    # that doesn't name the setting.
    with pytest.raises(ValueError, match=setting):
        SheepGrass(**{setting: value}, rng=1)


@pytest.mark.parametrize("setting", ["regrowth_time", "grass_energy"])
def test_numpy_integer_settings_still_build(setting):
    # Issue #16: the check must not reject integer-like values such as numpy's.
    numpy = pytest.importorskip("numpy")
    SheepGrass(**{setting: numpy.int64(4)}, rng=1)


# Recorded 2026-11-18 from the sheep-only model, before wolves existed.
SHEEP_ONLY_RNG42_SHEEP = [98, 101, 97, 93, 89, 95, 88, 85, 82, 78, 76, 71, 67, 66, 62, 60, 60, 59, 58, 60, 62, 61, 62, 61, 60, 59, 60, 57, 55, 58, 55, 61, 62, 59, 61, 60, 57, 61, 63, 64]
SHEEP_ONLY_RNG42_GRASS = [168, 145, 131, 118, 106, 93, 88, 77, 83, 77, 77, 80, 88, 89, 137, 158, 164, 165, 168, 171, 174, 175, 167, 163, 162, 159, 149, 145, 146, 150, 155, 166, 179, 174, 170, 174, 173, 183, 186, 183]


def table_after(model, steps):
    for _ in range(steps):
        model.step()
    return model.datacollector.get_model_vars_dataframe()


def test_sheep_only_run_is_unchanged():
    table = table_after(SheepGrass(rng=42), 40)
    assert table["Sheep"].tolist() == SHEEP_ONLY_RNG42_SHEEP
    assert table["Grass"].tolist() == SHEEP_ONLY_RNG42_GRASS


def test_wolf_settings_do_nothing_without_wolves():
    model = SheepGrass(wolves_arrive=0, wolf_gain=99, wolf_reproduce=1.0, rng=42)
    table = table_after(model, 40)
    assert table["Sheep"].tolist() == SHEEP_ONLY_RNG42_SHEEP
    assert table["Grass"].tolist() == SHEEP_ONLY_RNG42_GRASS
    assert set(table["Wolves"]) == {0}


def test_wolves_arrive_at_the_set_step():
    model = SheepGrass(width=5, height=5, initial_sheep=0, initial_wolves=4,
                       wolves_arrive=3, wolf_gain=50, wolf_reproduce=0.0, rng=1)
    assert table_after(model, 5)["Wolves"].tolist() == [0, 0, 0, 4, 4]


def test_wolves_can_arrive_at_step_zero():
    model = SheepGrass(width=5, height=5, initial_sheep=0, initial_wolves=4,
                       wolves_arrive=0, wolf_gain=50, wolf_reproduce=0.0, rng=1)
    assert table_after(model, 1)["Wolves"].tolist() == [4]


def test_wolves_arriving_after_the_run_ends_never_appear():
    model = SheepGrass(initial_wolves=5, wolves_arrive=1000, rng=1)
    assert set(table_after(model, 30)["Wolves"]) == {0}


def test_released_wolves_start_with_energy_between_1_and_twice_wolf_gain():
    model = SheepGrass(initial_wolves=50, wolf_gain=3, rng=1)
    model.release_wolves()
    energies = [w.energy for w in model.agents_by_type[Wolf]]
    assert len(energies) == 50
    assert all(1 <= e <= 6 for e in energies)
    assert len(set(energies)) > 1


def test_sheep_step_before_wolves_within_a_step(monkeypatch):
    order = []
    for kind in (Sheep, Wolf):
        original = kind.step
        def recording(self, original=original):
            order.append(type(self).__name__)
            original(self)
        monkeypatch.setattr(kind, "step", recording)
    model = SheepGrass(width=5, height=5, initial_sheep=10, initial_wolves=5,
                       wolves_arrive=0, reproduce_chance=0.0, wolf_reproduce=0.0, rng=1)
    model.step()
    assert "Wolf" in order
    first_wolf = order.index("Wolf")
    assert set(order[:first_wolf]) == {"Sheep"}
    assert set(order[first_wolf:]) == {"Wolf"}


def test_cub_does_not_act_in_the_step_it_is_born():
    model = SheepGrass(width=3, height=3, initial_sheep=0, initial_wolves=1,
                       wolves_arrive=0, wolf_gain=50, wolf_reproduce=1.0, rng=1)
    model.step()
    pack = list(model.agents_by_type[Wolf])
    assert len(pack) == 2
    assert pack[0].energy == pack[1].energy


def test_same_rng_gives_identical_runs_with_wolves():
    def run(rng):
        return table_after(SheepGrass(**WOLF_RUN, rng=rng), 120)

    assert run(1).equals(run(1))
    assert not run(1).equals(run(2))
    assert run(1)["Wolves"].max() > 0


@pytest.mark.parametrize(
    "setting, value",
    [("wolf_gain", 2.5), ("wolf_gain", 0), ("initial_wolves", 2.5),
     ("initial_wolves", -1), ("wolves_arrive", 2.5), ("wolves_arrive", -1)],
)
def test_wolf_settings_are_checked(setting, value):
    with pytest.raises(ValueError, match=setting):
        SheepGrass(**{setting: value}, rng=1)
