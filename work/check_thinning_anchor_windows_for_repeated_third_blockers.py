"""Verify thinning with shared anchors across two true third fibres."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import isqrt

from check_first_square_capacity_increment import clique_search
from check_paired_three_blocker_leaves import blockers
from check_shared_blockers_in_square_leaf_coalitions import independent, positive_square_difference


HOST = {0, 2, 5, 8, 10, 15, 22, 29, 32, 34, 37, 39}
ANCHORS = ({0, 2, 5}, {22, 29, 32})
FIBRES = {34: (18, 25), 37: (21, 36)}
PAIRS = {18: {2, 22}, 25: {0, 29}, 21: {5, 22}, 36: {0, 32}}


def check():
    _, _, extendable = clique_search(40)
    assert len(HOST) == 12 and independent(HOST) and max(HOST) == 39
    assert not extendable((1 << 40) - 1, 13)
    assert extendable((1 << 6) - 1, 3) and not extendable((1 << 6) - 1, 4)
    assert extendable((1 << 11) - 1, 5) and not extendable((1 << 11) - 1, 6)
    assert ANCHORS == (HOST & set(range(6)), HOST & set(range(22, 33)))

    for third, leaves in FIBRES.items():
        assert independent(leaves)
        assert PAIRS[leaves[0]].isdisjoint(PAIRS[leaves[1]])
        for leaf in leaves:
            assert leaf not in HOST
            assert blockers(leaf, HOST) == PAIRS[leaf] | {third}
            assert all(len(PAIRS[leaf] & pool) == 1 for pool in ANCHORS)
    assert {tuple(sorted((x, y))) for x, y in product(*FIBRES.values())
            if positive_square_difference(x, y)} == {(21, 25)}

    windows = ((range(18, 22), 16), (range(25, 26), 9), (range(36, 37), 1))
    for window, offset in windows:
        assert all(y + offset == x for x, group in FIBRES.items() for y in group if y in window)
    shifts = {abs(y - x + d_right - d_left)
              for (left, d_left), (right, d_right) in combinations(windows, 2)
              for x, y in product(left, right) if positive_square_difference(x, y)}
    shifts = {shift for shift in shifts if isqrt(shift) ** 2 != shift}
    assert shifts == {3}

    universe = sorted(set().union(*ANCHORS))
    counts = {34: Counter(), 37: Counter()}
    joint_repeats = 0
    surplus = 0
    for bits in product((0, 1), repeat=len(universe)):
        selected = {a for a, bit in zip(universe, bits) if bit}
        retained = {x: tuple(y for y in group if PAIRS[y] <= selected)
                    for x, group in FIBRES.items()}
        for x, group in retained.items():
            counts[x][len(group)] += 1
        if all(len(group) == 2 for group in retained.values()):
            joint_repeats += 1
        if any(len(group) == 2 for group in retained.values()):
            third, leaves = next((x, group) for x, group in retained.items() if len(group) == 2)
            old_hits = {third} | set().union(*(PAIRS[y] for y in leaves))
            assert independent((HOST - old_hits) | set(leaves))
            surplus += 1

    assert counts == {34: {0: 36, 1: 24, 2: 4}, 37: {0: 36, 1: 24, 2: 4}}
    assert Fraction(joint_repeats, 64) == Fraction(1, 64)
    assert Fraction(surplus, 64) == Fraction(7, 64)
    print("Exact D(40)=12. Two independent two-leaf fibres with disjoint anchor pairs within each.")
    print("All 64 anchor outcomes: individual repeats 1/16, joint repeat 1/64, max surplus expectation 7/64.")


if __name__ == "__main__":
    check()
