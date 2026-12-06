"""Verify an exact exterior support obstruction and a real defect-one repair."""

from itertools import combinations
from math import isqrt

from check_first_square_capacity_increment import clique_search


def mask(values):
    return sum(1 << x for x in values)


def square_conflict(x, y):
    gap = abs(x - y)
    return gap > 0 and isqrt(gap) ** 2 == gap


def check():
    _, cliques, exists = clique_search(49)
    for width, capacity in ((11, 5), (38, 12), (49, 14)):
        ambient = (1 << width) - 1
        assert exists(ambient, capacity) and not exists(ambient, capacity + 1)

    old_maxima = tuple(cliques((1 << 38) - 1, 12))
    local_maxima = tuple(cliques((1 << 11) - 1, 5))
    assert len(old_maxima) == 6 and len(local_maxima) == 3
    expected_outer = {(0, 3, 5, 8, 10), (0, 2, 5, 8, 10), (0, 2, 5, 7, 10)}
    assert set(local_maxima) == {mask(row) for row in expected_outer}
    support = 0
    for old in old_maxima:
        support |= old
    assert support == mask((0, 3, 5, 8, 10, 13, 15, 17, 20, 22, 24, 27, 29, 32, 34, 37))
    for template in local_maxima:
        support |= template << 38

    cover = ((0,), (3,), (5,), (27,), (10, 46), (34, 43), (32, 48), (8, 17), (37, 41),
             (15, 24, 40), (20, 29, 45), (13, 22, 38))
    covered = tuple(x for clique in cover for x in clique)
    assert len(cover) == 12 and len(covered) == len(set(covered)) and mask(covered) == support
    assert all(square_conflict(x, y) for clique in cover for x, y in combinations(clique, 2))
    assert exists(support, 12) and not exists(support, 13)

    host = {0, 3, 5, 8, 10, 13, 15, 20, 27, 32, 34, 37}
    local = {40, 42, 45, 47}
    assert mask(host) in old_maxima
    assert all(not square_conflict(x, y) for x, y in combinations(sorted(local), 2))
    assert all(38 <= x < 49 for x in local) and len(local) == 4
    neighbours = {x for x in host if any(square_conflict(x, y) for y in local)}
    assert neighbours == {15, 20}
    result = (host - neighbours) | local
    assert len(result) == 14 and all(not square_conflict(x, y) for x, y in combinations(sorted(result), 2))
    return len(old_maxima), len(local_maxima), len(covered), len(cover), len(result)


if __name__ == "__main__":
    print("Exact old and outer template counts, pooled support, square cliques, repaired size:", check())
