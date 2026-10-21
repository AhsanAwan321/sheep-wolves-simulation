from predprey.agents import GrassPatch


def test_eaten_grass_is_not_grown(make_world, grass_on):
    model = make_world(grown=True)
    grass = grass_on(model.grid.all_cells.cells[0])
    grass.get_eaten()
    assert grass.fully_grown is False
    assert grass.countdown == model.regrowth_time


def test_eaten_grass_regrows_after_exactly_regrowth_time_steps(make_world, grass_on):
    model = make_world(grown=True, regrowth_time=5)
    grass = grass_on(model.grid.all_cells.cells[0])
    grass.get_eaten()
    for _ in range(4):
        grass.step()
    assert grass.fully_grown is False
    grass.step()
    assert grass.fully_grown is True


def test_grown_grass_stays_grown(make_world, grass_on):
    model = make_world(grown=True)
    grass = grass_on(model.grid.all_cells.cells[0])
    for _ in range(50):
        grass.step()
    assert grass.fully_grown is True


def test_patch_starting_ungrown_uses_its_own_countdown(make_world, grass_on):
    model = make_world(grown=True, regrowth_time=30)
    cell = model.grid.all_cells.cells[0]
    grass_on(cell).remove()
    grass = GrassPatch(model, cell, fully_grown=False, countdown=2)
    grass.step()
    assert grass.fully_grown is False
    grass.step()
    assert grass.fully_grown is True


def test_eating_resets_a_countdown_that_differs_from_regrowth_time(make_world, grass_on):
    # make_world starts every patch at countdown=regrowth_time, which would
    # hide a get_eaten() that forgot to reset it. Start from 99 instead.
    model = make_world(grown=True, regrowth_time=5)
    grass = grass_on(model.grid.all_cells.cells[0])
    grass.countdown = 99
    grass.get_eaten()
    for _ in range(4):
        grass.step()
    assert grass.fully_grown is False
    grass.step()
    assert grass.fully_grown is True
