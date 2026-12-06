"""Exact integer checks for separate directional balance across physical cuts."""

from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import isqrt

from check_stable_thin_wing_square_cuts import exact_intervals


PERIOD = 3 ** 4 * 7 ** 2
LOCAL_THREE = (10, 19, 11, 1, 18, 0)
LOCAL_SEVEN = (1, 0, 6, 3, 5, 4)
LABELS = tuple(a + 81 * ((b - a) * pow(81, -1, 49) % 49)
               for a, b in zip(LOCAL_THREE, LOCAL_SEVEN))
TYPES = ((True, False), (False, True), (False, False))


def local_square(value, prime):
    power = 0
    while value % prime == 0:
        value //= prime
        power += 1
    return power % 2 == 0 and pow(value % prime, (prime - 1) // 2, prime) == 1


def signs(difference):
    return local_square(difference, 3), local_square(difference, 7)


def check_template():
    table = {(i, j): signs(LABELS[j] - LABELS[i]) for i, j in combinations(range(6), 2)}
    for (i, j), kind in table.items():
        assert kind in TYPES
        for quotient in range(-7, 8):
            assert signs(LABELS[j] - LABELS[i] + PERIOD * quotient) == kind
    for cut in range(1, 6):
        observed = {kind for (i, j), kind in table.items() if i < cut <= j}
        assert observed == set(TYPES)
    return LABELS, len(table)


def expand(seed, width):
    expanded = [label + PERIOD * (2 * branch * width + x)
                for branch, label in enumerate(LABELS) for x in seed]
    assert expanded == sorted(set(expanded))
    assert expanded[0] >= 0 and expanded[-1] < 12 * PERIOD * width
    return expanded, 12 * PERIOD * width


def check_all_rank_cuts(seed, width, layers):
    points = sorted(seed)
    original_width = width
    for _ in range(layers):
        points, width = expand(points, width)

    total = len(points)
    leaf_size = PERIOD ** layers * original_width
    densities = (Fraction(1, 6), Fraction(1, 20), Fraction(1, 100))[:layers]
    cut_deltas = {density: [[0] * (total + 1) for _ in TYPES] for density in densities}
    thresholds = {density: width // 12 ** (i + 1) for i, density in enumerate(densities)}
    checked = joint_positive = 0
    for i, j in combinations(range(total), 2):
        difference = points[j] - points[i]
        assert isqrt(difference) ** 2 != difference
        kind = signs(difference)
        if kind == (True, True):
            assert difference < leaf_size
            joint_positive += 1
        else:
            index = TYPES.index(kind)
            for density in densities:
                if difference >= thresholds[density]:
                    cut_deltas[density][index][i + 1] += 1
                    cut_deltas[density][index][j + 1] -= 1
        checked += 1

    cuts = 0
    for density, deltas in cut_deltas.items():
        counts = [0, 0, 0]
        for cut in range(1, total):
            for index, delta in enumerate(deltas):
                counts[index] += delta[cut]
            if min(cut, total - cut) >= density * total:
                assert min(counts) >= Fraction(1, 18) * (density * total) ** 2
                cuts += 1
    return checked, cuts, joint_positive


def check_undilated_exact_hosts(hosts):
    witnesses = []
    for width in range(14, len(hosts)):
        points = sorted(hosts[width])
        far_pairs = [(i, j, signs(points[j] - points[i]))
                     for i, j in combinations(range(len(points)), 2)
                     if 3 * (points[j] - points[i]) >= width]
        totals = Counter(kind for _, _, kind in far_pairs)
        if totals[True, True] or not all(totals[kind] for kind in TYPES):
            continue
        macro = [Counter(kind for i, j, kind in far_pairs if i < cut <= j)
                 for cut in range(1, len(points)) if 5 * min(cut, len(points) - cut) >= len(points)]
        if macro and all(counts[kind] for counts in macro for kind in TYPES):
            witnesses.append((width, len(points), tuple(totals[kind] for kind in TYPES), points))
    return witnesses


if __name__ == "__main__":
    capacities, exact_hosts = exact_intervals(67)
    print("CRT labels and cut-complete template pair count", check_template())
    totals = [0, 0, 0]
    for n in (11, 19, 29):
        for depth in (1, 2, 3):
            counts = check_all_rank_cuts(exact_hosts[n], n, depth)
            totals = [a + b for a, b in zip(totals, counts)]
    print("physical pairs, exact macroscopic cuts, joint-forward pairs confined to leaves", totals)
    print("undilated exact finite witnesses", check_undilated_exact_hosts(exact_hosts))
    assert all(capacities[21] ** 10 * width ** 7 > capacities[width] ** 10 * 21 ** 7
               for width in range(1, 21))
    print("width 21 is a strict left record at slope 7/10")
