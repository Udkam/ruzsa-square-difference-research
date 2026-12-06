"""Recompute private neighbour stars from exact interval extremizers."""

from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import comb, isqrt

from check_stable_thin_wing_square_cuts import exact_intervals, maximum_matching


def square(gap):
    return isqrt(abs(gap)) ** 2 == abs(gap)


def overlaps(a, menu):
    shifts = [sign * h for h in menu for sign in (-1, 1)]
    multiplicities = Counter(x + shift for x in a for shift in shifts)
    assert all(not any(x + 2 * h in a for x in a) for h in menu)
    repeated = sum(comb(j, 2) for j in multiplicities.values())
    collisions = sum(sum(x + h in a for x in a) for h in menu)
    return repeated, collisions, multiplicities


def choose_menu(a, shifts, size):
    full_repeated, full_collisions, _ = overlaps(a, shifts)
    choices = [(overlaps(a, menu), menu) for menu in combinations(shifts, size)]
    assert Fraction(sum(row[0][0] for row in choices), len(choices)) == Fraction(
        full_repeated * size * (size - 1), len(shifts) * (len(shifts) - 1)
    )
    assert Fraction(sum(row[0][1] for row in choices), len(choices)) == Fraction(
        full_collisions * size, len(shifts)
    )
    return min(choices, key=lambda row: sum(row[0][:2]))


def extract(a, menu, multiplicities, reverse):
    labels = sorted(a, reverse=reverse)
    leaves = {x: set() for x in a}
    unmatched, collisions, nonprivate = 0, 0, 0
    for h in menu:
        edges = {x: [y for y in labels if square(y + h - x)] for x in labels}
        matching = maximum_matching(edges)
        unmatched += len(a) - len(matching)
        for x, y in matching:
            if x == y + h:
                collisions += 1
                continue
            for center, neighbor in ((x, y + h), (y, x - h)):
                assert neighbor not in a and square(neighbor - center)
                if multiplicities[neighbor] == 1:
                    assert neighbor not in leaves[center]
                    leaves[center].add(neighbor)
                else:
                    nonprivate += 1
    count = sum(map(len, leaves.values()))
    assert len(set().union(*leaves.values())) == count
    assert 2 * len(a) * len(menu) - count == 2 * (unmatched + collisions) + nonprivate
    return unmatched, collisions, nonprivate, leaves


def verify_coalitions(a, leaves, delta):
    all_leaves = set().union(*leaves.values())
    blockers = {y: {x for x in a if square(y - x)} for y in all_leaves}
    limit = max(
        sum(square(y - z) for z in group if y != z)
        for y in all_leaves for group in leaves.values()
    )
    for size in range(1, min(3, len(a)) + 1):
        for coalition in map(set, combinations(a, size)):
            usable = set().union(*(leaves[x] for x in coalition))
            count = sum(blockers[y] <= coalition for y in usable)
            assert count <= (size + delta) * (1 + size * limit)


def check(capacities, hosts, n, h_max, size):
    a = hosts[n]
    shifts = tuple(2 * s * s for s in range(1, isqrt(h_max // 2) + 1))
    (repeated, old, multiplicities), menu = choose_menu(a, shifts, size)
    delta = capacities[n + h_max] - capacities[n]
    histograms = []
    for reverse in (False, True):
        unmatched, collisions, nonprivate, leaves = extract(
            a, menu, multiplicities, reverse
        )
        assert unmatched <= size * delta
        assert collisions <= old
        assert nonprivate <= 2 * repeated
        if n + 2 * h_max < len(capacities):
            verify_coalitions(a, leaves, capacities[n + 2 * h_max] - capacities[n])
        histograms.append(dict(sorted(Counter(map(len, leaves.values())).items())))
    print(
        f"N={n}, H={h_max}, A={len(a)}, menu={menu}, overlap={repeated}, "
        f"old collisions={old}, star size frequencies={histograms}"
    )


def main():
    capacities, hosts = exact_intervals(90)
    for fixture in [(8, 8, 2), (23, 18, 2), (40, 32, 3), (58, 32, 3), (71, 18, 2)]:
        check(capacities, hosts, *fixture)


if __name__ == "__main__":
    main()
