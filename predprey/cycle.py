"""Whether a run shows the dramatic predator-prey cycle the wolves spec asks for."""


def count_booms(wolves):
    """Count wolf booms: a rise to a peak of at least 10, then a fall below
    half of it. After a fall, a new rise only starts once the count climbs
    above twice the lowest point plus 5, so small wobbles don't count twice."""
    count, peak, rising, trough = 0, 0, True, 0
    for x in wolves:
        if rising:
            peak = max(peak, x)
            if peak >= 10 and x < peak / 2:
                count += 1
                rising, trough = False, x
        else:
            trough = min(trough, x)
            if x > 2 * trough + 5:
                rising, peak = True, x
    return count


def passes_cycle_checks(table, wolves_arrive, steps=500):
    """The wolves spec's three checks for one run: at least 2 wolf booms, the
    sheep falling below half their high after the wolves arrive, and both
    species alive at the end of a full-length run."""
    sheep, wolves = table["Sheep"].tolist(), table["Wolves"].tolist()
    alive = len(sheep) == steps and sheep[-1] > 0 and wolves[-1] > 0
    after = sheep[wolves_arrive:]
    return alive and count_booms(wolves) >= 2 and min(after) < max(after) / 2
