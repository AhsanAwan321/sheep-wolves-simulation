import operator

from mesa import Model
from mesa.datacollection import DataCollector
from mesa.discrete_space import OrthogonalMooreGrid

from predprey.agents import GrassPatch, Sheep, Wolf

# The wolves run (wolves spec): a bigger field, and 5 wolves arriving at step
# 50 once the sheep have settled. The model's own defaults stay sheep-only.
# Wolf values tuned 2026-11-18 with scripts/sweep-wolves; the student chose
# them (20 of seeds 1-20 and 37 of seeds 21-60 pass the cycle checks).
WOLF_RUN = dict(
    width=30,
    height=30,
    initial_sheep=225,
    initial_wolves=5,
    wolves_arrive=50,
    wolf_gain=14,
    wolf_reproduce=0.06,
)


def count_sheep(model):
    # agents_by_type has no Sheep entry until the first sheep is created.
    return len(model.agents_by_type.get(Sheep, ()))


def count_wolves(model):
    return len(model.agents_by_type.get(Wolf, ()))


def count_grown_grass(model):
    return sum(1 for g in model.agents_by_type.get(GrassPatch, ()) if g.fully_grown)


class SheepGrass(Model):
    """Sheep wander a wrapping grid, eating grass that regrows; wolves, if any,
    arrive at step wolves_arrive and eat the sheep."""

    def __init__(
        self,
        width=20,
        height=20,
        initial_sheep=100,
        grass_energy=4,
        regrowth_time=15,
        reproduce_chance=0.04,
        initial_wolves=0,
        wolves_arrive=50,
        wolf_gain=12,
        wolf_reproduce=0.05,
        rng=None,
    ):
        super().__init__(rng=rng)
        for name, value in (
            ("regrowth_time", regrowth_time),
            ("grass_energy", grass_energy),
            ("initial_wolves", initial_wolves),
            ("wolves_arrive", wolves_arrive),
            ("wolf_gain", wolf_gain),
        ):
            try:
                operator.index(value)
            except TypeError:
                raise ValueError(f"{name} must be an integer, not {value!r}") from None
        for name, value, lowest in (
            ("regrowth_time", regrowth_time, 1),
            ("initial_wolves", initial_wolves, 0),
            ("wolves_arrive", wolves_arrive, 0),
            ("wolf_gain", wolf_gain, 1),
        ):
            if value < lowest:
                raise ValueError(f"{name} must be at least {lowest}, not {value}")
        self.grass_energy = grass_energy
        self.regrowth_time = regrowth_time
        self.reproduce_chance = reproduce_chance
        self.initial_wolves = initial_wolves
        self.wolves_arrive = wolves_arrive
        self.wolf_gain = wolf_gain
        self.wolf_reproduce = wolf_reproduce
        self.steps_done = 0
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
            {"Sheep": count_sheep, "Wolves": count_wolves, "Grass": count_grown_grass}
        )
        self.running = count_sheep(self) > 0

    def release_wolves(self):
        cells = self.grid.all_cells.cells
        for _ in range(self.initial_wolves):
            energy = self.random.randint(1, 2 * self.wolf_gain)
            Wolf(self, self.random.choice(cells), energy=energy)

    def step(self):
        if self.steps_done == self.wolves_arrive:
            self.release_wolves()
        for kind in (Sheep, Wolf):
            animals = self.agents_by_type.get(kind)
            if animals:
                animals.shuffle_do("step")  # newborns wait until the next step
        self.agents_by_type[GrassPatch].do("step")
        self.datacollector.collect(self)
        self.running = count_sheep(self) > 0
        self.steps_done += 1
