import operator

from mesa import Model
from mesa.datacollection import DataCollector
from mesa.discrete_space import OrthogonalMooreGrid

from predprey.agents import GrassPatch, Sheep


def count_sheep(model):
    # agents_by_type has no Sheep entry until the first sheep is created.
    return len(model.agents_by_type.get(Sheep, ()))


def count_grown_grass(model):
    return sum(1 for g in model.agents_by_type.get(GrassPatch, ()) if g.fully_grown)


class SheepGrass(Model):
    """Sheep wander a wrapping grid, eating grass that regrows."""

    def __init__(
        self,
        width=20,
        height=20,
        initial_sheep=100,
        grass_energy=4,
        regrowth_time=30,
        reproduce_chance=0.04,
        rng=None,
    ):
        super().__init__(rng=rng)
        for name, value in (("regrowth_time", regrowth_time), ("grass_energy", grass_energy)):
            try:
                operator.index(value)
            except TypeError:
                raise ValueError(f"{name} must be an integer, not {value!r}") from None
        if regrowth_time < 1:
            raise ValueError(f"regrowth_time must be at least 1, not {regrowth_time}")
        self.grass_energy = grass_energy
        self.regrowth_time = regrowth_time
        self.reproduce_chance = reproduce_chance
        self.grid = OrthogonalMooreGrid((width, height), torus=True, random=self.random)

        for cell in self.grid.all_cells:
            if self.random.random() < 0.5:
                GrassPatch(self, cell, fully_grown=True, countdown=regrowth_time)
            else:
                countdown = self.random.randint(1, regrowth_time)
                GrassPatch(self, cell, fully_grown=False, countdown=countdown)

        cells = self.grid.all_cells.cells
        max_energy = max(1, 2 * grass_energy)
        for _ in range(initial_sheep):
            Sheep(self, self.random.choice(cells), energy=self.random.randint(1, max_energy))

        self.datacollector = DataCollector(
            {"Sheep": count_sheep, "Grass": count_grown_grass}
        )
        self.running = count_sheep(self) > 0

    def step(self):
        sheep = self.agents_by_type.get(Sheep)
        if sheep:
            sheep.shuffle_do("step")  # lambs born during this loop wait a step
        self.agents_by_type[GrassPatch].do("step")
        self.datacollector.collect(self)
        self.running = count_sheep(self) > 0
