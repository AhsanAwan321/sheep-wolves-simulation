from mesa.discrete_space import CellAgent, FixedAgent


class GrassPatch(FixedAgent):
    """The grass on one cell: grown, or counting down until it regrows."""

    def __init__(self, model, cell, fully_grown, countdown):
        super().__init__(model)
        self.cell = cell
        self.fully_grown = fully_grown
        self.countdown = countdown

    def step(self):
        if self.fully_grown:
            return
        self.countdown -= 1
        if self.countdown <= 0:
            self.fully_grown = True
            self.countdown = self.model.regrowth_time

    def get_eaten(self):
        self.fully_grown = False
        self.countdown = self.model.regrowth_time


class Sheep(CellAgent):
    """Moves to a random neighbouring cell, eats grass, and starves without it."""

    def __init__(self, model, cell, energy):
        super().__init__(model)
        self.cell = cell
        self.energy = energy

    def step(self):
        self.cell = self.cell.neighborhood.select_random_cell()
        self.energy -= 1
        self.eat()
        if self.energy <= 0:
            self.remove()
            return
        # TEMPORARY, issue #13: chance used as on/off, to show the new test fails.
        # The next commit puts back: self.random.random() < self.model.reproduce_chance
        if self.model.reproduce_chance:
            self.energy /= 2
            Sheep(self.model, self.cell, self.energy)

    def eat(self):
        grass = next(a for a in self.cell.agents if isinstance(a, GrassPatch))
        if grass.fully_grown:
            grass.get_eaten()
            self.energy += self.model.grass_energy
