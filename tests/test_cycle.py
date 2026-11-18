import pandas as pd
import pytest

from predprey.cycle import count_booms, passes_cycle_checks


@pytest.mark.parametrize(
    "wolves, booms",
    [
        ([2, 10, 4, 11, 5], 1),   # the dip to 5 is a wobble, not a second boom
        ([0, 12, 5, 20, 9], 2),
        ([10, 4, 14, 6], 2),
        ([9, 3, 9, 3], 0),        # a peak under 10 never counts
        ([0, 0, 0], 0),
        ([], 0),
    ],
)
def test_count_booms(wolves, booms):
    assert count_booms(wolves) == booms


def table(sheep, wolves):
    return pd.DataFrame({"Sheep": sheep, "Wolves": wolves, "Grass": [0] * len(sheep)})


GOOD_SHEEP = [100, 40, 90, 30, 80, 60]
GOOD_WOLVES = [0, 20, 5, 30, 8, 6]


@pytest.mark.parametrize(
    "sheep, wolves, passes",
    [
        (GOOD_SHEEP, GOOD_WOLVES, True),
        (GOOD_SHEEP, GOOD_WOLVES[:-1] + [0], False),           # wolves dead at the end
        (GOOD_SHEEP, [0, 20, 5, 6, 7, 8], False),               # only one boom
        ([100, 80, 90, 70, 80, 60], GOOD_WOLVES, False),        # sheep never below half
    ],
)
def test_passes_cycle_checks(sheep, wolves, passes):
    assert passes_cycle_checks(table(sheep, wolves), wolves_arrive=0, steps=6) is passes


def test_passes_cycle_checks_needs_the_full_run():
    assert passes_cycle_checks(table(GOOD_SHEEP, GOOD_WOLVES), wolves_arrive=0, steps=7) is False



def test_wolf_run_cycles_dramatically_in_most_seeds():
    # About 90% of seeds pass (wolves spec, Tuning result), so this sits a few
    # seeds above the bar and moves when the random stream changes. If it
    # fails just under 15 after a change that adds random draws, re-run
    # scripts/sweep-wolves before changing the model.
    from predprey.model import WOLF_RUN, SheepGrass
    from run import run

    passing = sum(
        passes_cycle_checks(run(SheepGrass(**WOLF_RUN, rng=seed), 500), WOLF_RUN["wolves_arrive"])
        for seed in range(1, 21)
    )
    assert passing >= 15, passing
