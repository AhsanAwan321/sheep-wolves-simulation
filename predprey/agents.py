from mesa.discrete_space import FixedAgent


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
