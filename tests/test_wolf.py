from predprey.agents import Sheep, Wolf


def wolves_in(model):
    return [a for a in model.agents if isinstance(a, Wolf)]


def sheep_in(model):
    return [a for a in model.agents if isinstance(a, Sheep)]


def sheep_on_every_cell_but(model, cell):
    for other in model.grid.all_cells:
        if other is not cell:
            Sheep(model, other, energy=5)


def test_wolf_only_moves_to_neighbouring_cells(make_world):
    model = make_world(width=6, height=6)
    wolf = Wolf(model, model.grid.all_cells.cells[0], energy=100)
    for _ in range(20):
        before = wolf.cell
        wolf.step()
        assert wolf.cell in before.neighborhood.cells


def test_wolf_loses_one_energy_a_step_without_sheep(make_world):
    model = make_world()
    wolf = Wolf(model, model.grid.all_cells.cells[0], energy=5)
    wolf.step()
    assert wolf.energy == 4


def test_wolf_eats_a_sheep_on_its_new_cell(make_world):
    # 3x3 torus: every other cell is a neighbour, and each has one sheep.
    model = make_world(wolf_gain=12)
    start = model.grid.all_cells.cells[0]
    sheep_on_every_cell_but(model, start)
    wolf = Wolf(model, start, energy=5)
    wolf.step()
    assert wolf.energy == 5 - 1 + 12
    assert len(sheep_in(model)) == 7
    assert not any(isinstance(a, Sheep) for a in wolf.cell.agents)


def test_eaten_sheep_is_gone_from_model_and_cell(make_world):
    model = make_world()
    cell = model.grid.all_cells.cells[0]
    sheep = Sheep(model, cell, energy=5)
    Wolf(model, cell, energy=5).eat()
    assert sheep not in model.agents
    assert sheep.cell is None
    assert sheep not in cell.agents


def test_wolf_eats_on_the_cell_it_moves_to(make_world):
    model = make_world()
    start = model.grid.all_cells.cells[0]
    sheep = Sheep(model, start, energy=5)
    wolf = Wolf(model, start, energy=5)
    wolf.step()
    assert wolf.energy == 4
    assert sheep in model.agents


def test_wolf_eats_only_one_sheep_when_several_are_there(make_world):
    model = make_world(wolf_gain=12)
    cell = model.grid.all_cells.cells[0]
    for _ in range(3):
        Sheep(model, cell, energy=5)
    wolf = Wolf(model, cell, energy=5)
    wolf.eat()
    assert len(sheep_in(model)) == 2
    assert wolf.energy == 17


def test_two_wolves_one_sheep_only_first_eats(make_world):
    model = make_world(wolf_gain=12)
    cell = model.grid.all_cells.cells[0]
    Sheep(model, cell, energy=5)
    first, second = Wolf(model, cell, energy=5), Wolf(model, cell, energy=5)
    first.eat()
    second.eat()
    assert (first.energy, second.energy) == (17, 5)


def test_wolf_that_runs_out_of_energy_is_removed(make_world):
    model = make_world()
    wolf = Wolf(model, model.grid.all_cells.cells[0], energy=1)
    wolf.step()
    assert wolf not in model.agents
    assert wolf.cell is None


def test_wolf_on_last_energy_that_finds_a_sheep_survives(make_world):
    model = make_world(wolf_gain=12)
    start = model.grid.all_cells.cells[0]
    sheep_on_every_cell_but(model, start)
    wolf = Wolf(model, start, energy=1)
    wolf.step()
    assert wolf in model.agents
    assert wolf.energy == 12


def test_wolf_always_breeds_when_chance_is_one(make_world):
    model = make_world(wolf_reproduce=1.0)
    parent = Wolf(model, model.grid.all_cells.cells[0], energy=10)
    parent.step()  # 10 - 1 = 9, then split
    pack = wolves_in(model)
    assert len(pack) == 2
    cub = next(w for w in pack if w is not parent)
    assert cub.cell is parent.cell
    assert parent.energy == cub.energy == 4.5


def test_wolf_never_breeds_when_chance_is_zero(make_world):
    model = make_world(wolf_reproduce=0.0)
    Wolf(model, model.grid.all_cells.cells[0], energy=10).step()
    assert len(wolves_in(model)) == 1


def test_starving_wolf_does_not_breed(make_world):
    model = make_world(wolf_reproduce=1.0)
    Wolf(model, model.grid.all_cells.cells[0], energy=1).step()
    assert wolves_in(model) == []


def test_wolf_reproduce_between_0_and_1_is_used_as_given(make_world):
    model = make_world(wolf_reproduce=0.2)
    cell = model.grid.all_cells.cells[0]
    cubs = 0
    for _ in range(500):
        Wolf(model, cell, energy=10).step()
        pack = wolves_in(model)
        cubs += len(pack) - 1
        for wolf in pack:
            wolf.remove()
    assert 60 <= cubs <= 140, cubs
