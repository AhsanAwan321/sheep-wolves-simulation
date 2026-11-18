"""Run the wolves, sheep and grass model with no graphics and print the populations."""

from predprey.model import WOLF_RUN, SheepGrass


def run(model, steps):
    for _ in range(steps):
        if not model.running:
            break
        model.step()
    return model.datacollector.get_model_vars_dataframe()


if __name__ == "__main__":
    table = run(SheepGrass(**WOLF_RUN, rng=42), steps=500)
    print(table.tail(10))
