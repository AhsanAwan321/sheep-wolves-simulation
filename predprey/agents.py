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


class Animal(CellAgent):
    """Moves to a random neighbouring cell, loses 1 energy, eats, starves at 0
    energy, and sometimes breeds by splitting its energy with a newborn.

    Subclasses say what they eat (eat) and how often they breed (breed_chance).
    """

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
        if self.random.random() < self.breed_chance():
            self.energy /= 2
            type(self)(self.model, self.cell, self.energy)

    def eat(self):
        raise NotImplementedError

    def breed_chance(self):
        raise NotImplementedError


class Sheep(Animal):
    """Eats the grass on its cell if it is grown; starves without it."""

    def eat(self):
        grass = next(a for a in self.cell.agents if isinstance(a, GrassPatch))
        if grass.fully_grown:
            grass.get_eaten()
            self.energy += self.model.grass_energy

    def breed_chance(self):
        return self.model.reproduce_chance


class Wolf(Animal):
    """Eats one sheep on its cell, if there is one; starves without them."""

    def eat(self):
        prey = [a for a in self.cell.agents if isinstance(a, Sheep)]
        if prey:
            self.random.choice(prey).remove()
            self.energy += self.model.wolf_gain

    def breed_chance(self):
        return self.model.wolf_reproduce
