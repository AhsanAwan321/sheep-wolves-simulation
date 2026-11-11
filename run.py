"""Run the sheep and grass model with no graphics and print the populations."""

from predprey.model import SheepGrass


def run(model, steps):
    for _ in range(steps):
        if not model.running:
            break
        model.step()
    return model.datacollector.get_model_vars_dataframe()


if __name__ == "__main__":
    table = run(SheepGrass(rng=42), steps=200)
    print(table.tail(10))
