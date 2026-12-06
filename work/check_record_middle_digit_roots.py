"""Check root migration under independent row permutations at an exact record."""

from collections import Counter
from itertools import combinations, product
from math import isqrt

from check_first_square_capacity_increment import clique_search


def points(mask):
    return tuple(x for x in range(mask.bit_length()) if mask & (1 << x))


def square_edges(values):
    edges = set()
    for x, y in combinations(values, 2):
        root = isqrt(y - x)
        if root**2 == y - x:
            edges.add((x, y, root))
    return edges


def roots(values):
    return frozenset(r for _, _, r in square_edges(values))


def capacities_from_ends(n, adjacency, extendable):
    capacities = [0, 1]
    for length in range(2, n + 1):
        last = 1 << (length - 1)
        common = ((1 << length) - 1) & adjacency[0] & adjacency[length - 1]
        improves = bool(adjacency[0] & last) and extendable(common, capacities[-1] - 1)
        capacities.append(capacities[-1] + improves)
    return capacities


def repacked_profiles(cliques, first_count, second_width):
    lower = cliques((1 << 16) - 1, first_count)
    upper = list(cliques((1 << second_width) - 1, 4))
    yield from (points(left | (right << 16)) for left, right in product(lower, upper))


def expanded(values):
    return tuple(x % 16 + 64 * (x // 16) for x in values)


def check_record_hosts(cliques, capacities):
    n = 73
    assert capacities[n] == 20 and capacities[32] == 10
    assert all(capacities[n]**5 * u**3 > capacities[u]**5 * n**3 for u in range(1, n))
    hosts = [points(mask) for mask in cliques((1 << n) - 1, capacities[n])]
    assert len(hosts) == 12
    small_img = (0, 2, 5, 7, 10, 15, 17, 19, 22, 24)
    large_img = tuple(sorted(small_img + (12,)))
    tally = Counter()
    for host in hosts:
        image = tuple(x % 16 + 16 * (x // 64) for x in host if (x // 16) % 4 == 0)
        assert square_edges(image) == {(10, 19, 3), (15, 19, 2), (15, 24, 3)}
        tally[image] += 1
    assert tally == {small_img: 4, large_img: 8}
    print("I73: at the 3/5 record, all 12 hosts share the same compressed three-edge path; 8 exceed D(32).")


def check_repacking(cliques):
    support = Counter()
    legal_expansion = Counter()
    for image in repacked_profiles(cliques, 7, 16):
        support[roots(image)] += 1
        if not square_edges(expanded(image)):
            legal_expansion[roots(image)] += 1
    assert sum(support.values()) == 888 and frozenset() not in support
    assert {next(iter(r)) for r in support if len(r) == 1} == {3, 4, 5}
    assert all(r & {3, 4, 5} for r in support)
    assert {next(iter(r)) for r in legal_expansion if len(r) == 1} == {3, 5}
    assert all(r & {3, 5} for r in legal_expansion)

    for lower_count, expected, clean in ((6, 31, 3), (7, 2, 0)):
        physically_legal = [
            image for image in repacked_profiles(cliques, lower_count, 9)
            if not square_edges(expanded(image))
        ]
        assert len(physically_legal) == expected
        assert sum(not square_edges(image) for image in physically_legal) == clean
        if lower_count == 7:
            assert all(roots(image) == {2, 3} for image in physically_legal)
    print("Free repacking (7,4): 888 layouts; unique minimum universal root set {3,4,5}.")
    print("Legal expansion without an outer endpoint: unique minimum universal root set {3,5}.")
    print("Physically legal repacking (7,4): 2 layouts, both bad; (6,4): 3 of 31 clean in isolation.")


if __name__ == "__main__":
    adjacency, clique_iterator, exists = clique_search(73)
    check_record_hosts(clique_iterator, capacities_from_ends(73, adjacency, exists))
    check_repacking(clique_iterator)
