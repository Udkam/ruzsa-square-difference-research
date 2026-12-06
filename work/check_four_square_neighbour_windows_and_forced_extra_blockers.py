"""Check the seven-window root chart and repeated exact reflected leaves."""

from itertools import combinations, product
from math import isqrt

from check_first_square_capacity_increment import clique_search
from check_paired_three_blocker_leaves import blockers
from check_record_middle_digit_roots import capacities_from_ends, points
from check_shared_blockers_in_square_leaf_coalitions import independent, positive_square_difference


OLD = (0, 840, 1680)
LEAF = (-529, -1, 1681, 2209)
REFLECTED_HOST = {0, 6, 8, 11, 14, 19, 21, 26, 32, 38, 40, 43, 45}


def visible_squares(distance, width):
    low, high = distance - width, distance + width
    assert low > 0
    return tuple(root * root for root in range(isqrt(low - 1) + 1, isqrt(high) + 1))


def check_chart():
    differences = {b - a for offsets in (OLD, LEAF) for a, b in combinations(offsets, 2)}
    assert differences == {528, 840, 1680, 1682, 2210, 2738}
    assert independent(OLD) and independent(LEAF)
    roots = tuple(tuple(isqrt(abs(o - f)) for o in OLD) for f in LEAF)
    assert roots == ((23, 37, 47), (1, 29, 41), (41, 29, 1), (47, 37, 23))
    assert all(root * root == abs(o - f) for f, row in zip(LEAF, roots)
               for o, root in zip(OLD, row))

    adjacency, cliques, extendable = clique_search(60)
    capacities = capacities_from_ends(60, adjacency, extendable)
    for width in (1, 2, 7, 25, 60):
        q = next(q for q in range(48 * width, 96 * width + 1)
                 if all(not visible_squares(d * q * q, width) for d in differences))
        for o, f in product(OLD, LEAF):
            distance = abs(o - f) * q * q
            assert visible_squares(distance, width - 1) == (distance,)
        seed = points(next(cliques((1 << width) - 1, capacities[width])))
        origin = 529 * q * q
        old_points = {origin + o * q * q + x for o, x in product(OLD, seed)}
        leaf_points = {origin + f * q * q + x for f, x in product(LEAF, seed)}
        assert len(old_points) == 3 * capacities[width] and independent(old_points)
        assert len(leaf_points) == 4 * capacities[width] and independent(leaf_points)
        for f, x in product(LEAF, seed):
            y = origin + f * q * q + x
            assert blockers(y, old_points) == {origin + o * q * q + x for o in OLD}
        print(f"U={width}: q={q}, exact local seed size {capacities[width]}, all chart edges verified.")


def check_reflection():
    _, _, extendable = clique_search(46)
    assert len(REFLECTED_HOST) == 13 and independent(REFLECTED_HOST)
    assert not extendable((1 << 46) - 1, 14)
    rows = ((26, 17, 8, {8, 21, 26}), (26, 25, 0, {0, 21, 26}),
            (32, 23, 14, {14, 19, 32}), (32, 31, 6, {6, 32, 40}))
    for x, y, anchor, expected in rows:
        assert anchor + y - 2 * x == -27
        assert {x, anchor} <= expected and blockers(y, REFLECTED_HOST) == expected
    assert independent((17, 25)) and independent((23, 31))
    print("Exact D(46)=13: c=-27 yields two compatible rank-three leaves at each of 26 and 32.")


if __name__ == "__main__":
    check_chart()
    check_reflection()
