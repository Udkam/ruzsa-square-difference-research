"""Check the fractional assignment obstruction on a true square plateau."""

from itertools import combinations
from math import isqrt

from check_first_square_capacity_increment import clique_search


A = {0, 3, 6, 8, 11, 13, 18, 21, 23, 26}
MATCHING = ((0, 23), (18, 0), (3, 26), (8, 6), (6, 3),
            (13, 11), (26, 8), (11, 13), (23, 21), (21, 18))
Q = {-2, 2, 4, 5, 9, 15, 16, 20, 24, 28}


def positive_square_difference(x, y):
    distance = abs(y - x)
    return distance > 0 and isqrt(distance) ** 2 == distance


def independent(values):
    return all(not positive_square_difference(x, y) for x, y in combinations(values, 2))


def blockers_of(leaves, blocker_lists):
    return set().union(*(blocker_lists[y] for y in leaves))


def check():
    _, _, extendable = clique_search(31)
    assert len(A) == 10 and independent(A) and min(A) == 0 and max(A) == 26
    assert not extendable((1 << 31) - 1, 11)

    shift = 2
    assert {x for x, _ in MATCHING} == {y for _, y in MATCHING} == A
    assert len(MATCHING) == len(A)
    assert {x - shift for x in A}.isdisjoint({x + shift for x in A})
    leaves = set()
    collision_count = 0
    for x, y in MATCHING:
        if x == y + shift:
            collision_count += 1
            continue
        for center, leaf in ((x, y + shift), (y, x - shift)):
            assert positive_square_difference(center, leaf)
            assert leaf not in A and leaf not in leaves
            leaves.add(leaf)
    assert len(leaves) == 14 and collision_count == 3

    blockers = {y: {x for x in A if positive_square_difference(x, y)} for y in leaves}
    coalition = A - {26}
    released = {y for y in leaves if blockers[y] <= coalition}
    assert released == Q | {19}
    assert blockers_of(Q, blockers) == coalition
    assert all(independent({y for y in Q if x in blockers[y]}) for x in coalition)
    assert len(Q) == len(coalition) + 1
    assert positive_square_difference(-2, 2) and blockers[-2].isdisjoint(blockers[2])

    max_independent = 0
    for size in range(1, len(released) + 1):
        for subset in combinations(released, size):
            if independent(subset):
                assert len(blockers_of(subset, blockers)) >= size
                max_independent = max(size, max_independent)
    assert max_independent == 6

    tight = (5, 15, 20)
    removed = {6, 11, 21}
    assert blockers_of(tight, blockers) == removed
    assert independent((A - removed) | set(tight))
    assert all(len(blockers_of(subset, blockers)) > len(subset)
               for size in (1, 2) for subset in combinations(tight, size))
    print("D(27)=D(31)=10. Fourteen private leaves, eleven released, independence number six.")
    print("Ten-leaf fractional assignment fails using nine actual blockers. All independent subsets pass Hall.")
    print("Exact minimal tight replacement: {6,11,21} -> {5,15,20}.")


if __name__ == "__main__":
    check()
