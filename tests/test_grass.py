from predprey.agents import GrassPatch


def grass_on(cell):
    return next(a for a in cell.agents if isinstance(a, GrassPatch))


def test_eaten_grass_is_not_grown(make_world):
    model = make_world(grown=True)
    grass = grass_on(model.grid.all_cells.cells[0])
    grass.get_eaten()
    assert grass.fully_grown is False
    assert grass.countdown == model.regrowth_time


def test_eaten_grass_regrows_after_exactly_regrowth_time_steps(make_world):
    model = make_world(grown=True, regrowth_time=5)
    grass = grass_on(model.grid.all_cells.cells[0])
    grass.get_eaten()
    for _ in range(4):
        grass.step()
    assert grass.fully_grown is False
    grass.step()
    assert grass.fully_grown is True


def test_grown_grass_stays_grown(make_world):
    model = make_world(grown=True)
    grass = grass_on(model.grid.all_cells.cells[0])
    for _ in range(50):
        grass.step()
    assert grass.fully_grown is True


def test_patch_starting_ungrown_uses_its_own_countdown(make_world):
    model = make_world(grown=True, regrowth_time=30)
    cell = model.grid.all_cells.cells[0]
    grass_on(cell).remove()
    grass = GrassPatch(model, cell, fully_grown=False, countdown=2)
    grass.step()
    assert grass.fully_grown is False
    grass.step()
    assert grass.fully_grown is True
