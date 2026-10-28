from predprey.agents import Sheep


def test_sheep_on_grown_grass_eats_it(make_world, grass_on):
    model = make_world(grown=True, grass_energy=4)
    cell = model.grid.all_cells.cells[0]
    sheep = Sheep(model, cell, energy=5)
    sheep.eat()
    assert sheep.energy == 9
    assert grass_on(cell).fully_grown is False


def test_sheep_on_ungrown_grass_gains_nothing(make_world):
    model = make_world(grown=False)
    sheep = Sheep(model, model.grid.all_cells.cells[0], energy=5)
    sheep.eat()
    assert sheep.energy == 5


def test_two_sheep_one_patch_only_first_eats(make_world):
    model = make_world(grown=True, grass_energy=4)
    cell = model.grid.all_cells.cells[0]
    first = Sheep(model, cell, energy=5)
    second = Sheep(model, cell, energy=5)
    first.eat()
    second.eat()
    assert first.energy == 9
    assert second.energy == 5


def test_step_costs_one_energy_without_grass(make_world):
    model = make_world(grown=False)
    sheep = Sheep(model, model.grid.all_cells.cells[0], energy=5)
    sheep.step()
    assert sheep.energy == 4


def test_sheep_that_runs_out_of_energy_is_removed(make_world):
    model = make_world(grown=False)
    sheep = Sheep(model, model.grid.all_cells.cells[0], energy=1)
    sheep.step()
    assert sheep not in model.agents
    assert sheep.cell is None
    assert all(sheep not in cell.agents for cell in model.grid.all_cells)


def test_sheep_on_last_energy_that_finds_grass_survives(make_world):
    # On a 3x3 torus every other cell is a neighbour, and all are grown.
    model = make_world(grown=True, grass_energy=4)
    sheep = Sheep(model, model.grid.all_cells.cells[0], energy=1)
    sheep.step()
    assert sheep in model.agents
    assert sheep.energy == 4


def test_sheep_only_moves_to_neighbouring_cells(make_world):
    model = make_world(width=6, height=6, grown=False)
    sheep = Sheep(model, model.grid.all_cells.cells[0], energy=100)
    for _ in range(20):
        before = sheep.cell
        sheep.step()
        assert sheep.cell in before.neighborhood.cells


def test_sheep_eats_on_the_cell_it_moves_to(make_world, grass_on):
    # Only the starting cell is grown. On a 3x3 torus every other cell is a
    # neighbour and bare, so a sheep that moves and then eats gains nothing.
    model = make_world(grown=False, grass_energy=4)
    start = model.grid.all_cells.cells[0]
    grass_on(start).fully_grown = True
    sheep = Sheep(model, start, energy=5)

    sheep.step()

    assert sheep.cell is not start
    assert sheep.energy == 4
    assert grass_on(start).fully_grown is True


def sheep_in(model):
    return [a for a in model.agents if isinstance(a, Sheep)]


def test_sheep_always_reproduces_when_chance_is_one(make_world):
    model = make_world(grown=False, reproduce_chance=1.0)
    parent = Sheep(model, model.grid.all_cells.cells[0], energy=10)
    parent.step()  # 10 - 1 = 9 energy, then split
    flock = sheep_in(model)
    assert len(flock) == 2
    lamb = next(s for s in flock if s is not parent)
    assert lamb.cell is parent.cell
    assert parent.energy + lamb.energy == 9
    assert parent.energy == lamb.energy


def test_sheep_never_reproduces_when_chance_is_zero(make_world):
    model = make_world(grown=False, reproduce_chance=0.0)
    Sheep(model, model.grid.all_cells.cells[0], energy=10)
    for sheep in sheep_in(model):
        sheep.step()
    assert len(sheep_in(model)) == 1


def test_dying_sheep_does_not_reproduce(make_world):
    model = make_world(grown=False, reproduce_chance=1.0)
    Sheep(model, model.grid.all_cells.cells[0], energy=1)
    sheep_in(model)[0].step()
    assert sheep_in(model) == []


def test_reproduce_chance_between_0_and_1_is_used_as_given(make_world):
    # At chance 0 or 1, `random() < chance` and wrong versions such as
    # `random() < 1 - chance` behave the same. At 0.2 they don't (0.5 would
    # not do: 1 - 0.5 is 0.5). 500 one-step trials should give about 100
    # lambs; the wide range keeps the test about the formula, not the seed.
    model = make_world(grown=False, reproduce_chance=0.2)
    cell = model.grid.all_cells.cells[0]
    lambs = 0
    for _ in range(500):
        Sheep(model, cell, energy=10).step()
        flock = sheep_in(model)
        lambs += len(flock) - 1
        for sheep in flock:
            sheep.remove()
    assert 60 <= lambs <= 140, lambs
