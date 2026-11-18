import pytest
from mesa import Model
from mesa.discrete_space import OrthogonalMooreGrid

from predprey.agents import GrassPatch


def _make_world(
    width=3,
    height=3,
    grown=False,
    grass_energy=4,
    regrowth_time=30,
    reproduce_chance=0.0,
    wolf_gain=12,
    wolf_reproduce=0.0,
):
    """A bare Mesa model with a grid and grass, but no SheepGrass logic.

    Agent tests use this so they can place every agent by hand.
    """
    model = Model(rng=1)
    model.grass_energy = grass_energy
    model.regrowth_time = regrowth_time
    model.reproduce_chance = reproduce_chance
    model.wolf_gain = wolf_gain
    model.wolf_reproduce = wolf_reproduce
    model.grid = OrthogonalMooreGrid((width, height), torus=True, random=model.random)
    for cell in model.grid.all_cells:
        GrassPatch(model, cell, fully_grown=grown, countdown=regrowth_time)
    return model


@pytest.fixture
def make_world():
    return _make_world


def _grass_on(cell):
    """The GrassPatch on a cell (every cell in make_world has exactly one)."""
    return next(a for a in cell.agents if isinstance(a, GrassPatch))


@pytest.fixture
def grass_on():
    return _grass_on
