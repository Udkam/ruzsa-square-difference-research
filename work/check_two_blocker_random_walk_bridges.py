"""Check the bridge estimates on rational kernels and an actual integer replacement."""

from fractions import Fraction
from itertools import combinations, product
from math import isqrt

from check_stable_thin_wing_square_cuts import exact_intervals


def edge(x, y):
    return tuple(sorted((x, y)))


def matmul(left, right):
    size = len(left)
    return [
        [sum(left[i][k] * right[k][j] for k in range(size)) for j in range(size)]
        for i in range(size)
    ]


def lazy_bridge_fixture():
    size, mix = 9, 5
    missing = {(0, 1), (3, 4), (6, 7)}
    all_edges = [e for e in combinations(range(size), 2) if e not in missing]
    edge_index = {e: index for index, e in enumerate(all_edges)}

    def incompatible(first, second):
        return abs(edge_index[first] - edge_index[second]) <= 1

    assert incompatible(all_edges[0], all_edges[1])
    assert incompatible(all_edges[1], all_edges[2])
    assert not incompatible(all_edges[0], all_edges[2])
    degree = [sum(i in e for e in all_edges) for i in range(size)]
    stationary = [Fraction(d, sum(degree)) for d in degree]
    local = max(
        sum(vertex in e and incompatible(e, first) for e in all_edges)
        for vertex, first in product(range(size), all_edges)
    )
    kernel = [
        [
            Fraction(1, 2) if i == j else
            Fraction(1, 2 * degree[i]) if edge(i, j) in edge_index else Fraction()
            for j in range(size)
        ]
        for i in range(size)
    ]
    times = 3 * mix + 2
    powers = [[[Fraction(i == j) for j in range(size)] for i in range(size)]]
    for _ in range(times):
        powers.append(matmul(powers[-1], kernel))
    for elapsed in range(mix, times + 1):
        assert all(
            stationary[y] / 2 <= powers[elapsed][x][y] <= 2 * stationary[y]
            for x, y in product(range(size), repeat=2)
        )
    traversals = [
        (x, y) for x, y in product(range(size), repeat=2) if edge(x, y) in edge_index
    ]
    time_pairs = ((1, 2, "suffix"), (1, times, "gap"), (times - 1, times, "prefix"))
    for u, v in ((0, 8), (8, 1)):
        for first, second, case in time_pairs:
            prefix, gap, suffix = first - 1, second - first - 1, times - second
            numerator = sum(
                powers[prefix][u][a] * kernel[a][b] * powers[gap][b][c]
                * kernel[c][d] * powers[suffix][d][v]
                for (a, b), (c, d) in product(traversals, repeat=2)
                if incompatible(edge(a, b), edge(c, d))
            )
            probability = numerator / powers[times][u][v]
            assert 0 < probability <= Fraction(2 * local, min(degree))
            print(f"{u}->{v} long {case}: conflict probability={float(probability):.5f}")
        for z in set(range(size)) - {u, v}:
            assert all(
                powers[i][u][z] * powers[times - i][z][v] / powers[times][u][v]
                <= Fraction(4, min(degree))
                for i in range(times + 1)
            )


def square(x, y):
    gap = abs(x - y)
    return gap > 0 and isqrt(gap) ** 2 == gap


def blockers(a, y):
    return frozenset(x for x in a if square(x, y))


def integer_fixtures():
    a = {0, 2, 7, 14, 24}
    assert not any(square(x, y) for x, y in combinations(a, 2))
    endpoints = (2, 24)
    arms = {0: (1, 25), 7: (3, 8), 14: (18, 15)}
    leaves = {y for pair in arms.values() for y in pair}
    assert len(leaves) == len(a) + 1
    for middle, pair in arms.items():
        for endpoint, y in zip(endpoints, pair):
            assert blockers(a, y) == frozenset({middle, endpoint})
    assert not any(square(x, y) for x, y in combinations(leaves, 2))
    print(f"Actual I26 theta: {len(a)} old sites, {len(leaves)} compatible leaves")

    capacities, hosts = exact_intervals(31)
    for n in (15, 23, 27, 31):
        host = hosts[n]
        assert len(host) == capacities[n]
        low_degree = [
            y for y in range(n) if y not in host and len(blockers(host, y)) == 2
        ]
        for size in range(1, len(low_degree) + 1):
            for subset in combinations(low_degree, size):
                if not any(square(x, y) for x, y in combinations(subset, 2)):
                    assert len(set().union(*(blockers(host, y) for y in subset))) >= size
        print(f"Exact I{n}: S={len(host)}, two-blocker exterior sites={len(low_degree)}")


def overlapping_window_fixtures():
    capacities, hosts = exact_intervals(31)
    total_pairs = 0
    tight_pairs = 0
    disjoint_local_witnesses = 0
    for n in (23, 27, 31):
        host = hosts[n]
        global_blockers = {y: blockers(host, y) for y in range(n) if y not in host}
        windows = []
        for width in range(6, 13):
            for start in range(n + 1 - width):
                window = set(range(start, start + width))
                occupancy = len(host & window)
                deficit = capacities[width] - occupancy
                local = {y: global_blockers[y] & window for y in window if y not in host}
                zeros = sum(not neighbors for neighbors in local.values())
                assert zeros * capacities[width] <= (2 * width - 1) * deficit
                windows.append((window, local, deficit))
        for (first, left, dl), (second, right, dr) in combinations(windows, 2):
            overlap = first & second
            if not overlap or first <= second or second <= first:
                continue
            total_pairs += 1
            tight_pairs += dl == dr == 0
            shared = {y for y in overlap if y not in host and left[y] & right[y]}
            assert len(shared) <= 2 * capacities[len(overlap)] * isqrt(len(overlap) - 1)
            for y in overlap - host - shared:
                if len(left[y]) >= 3 and len(right[y]) >= 3:
                    assert len(global_blockers[y]) >= 6
                    disjoint_local_witnesses += 1
    print(
        f"Overlapping integer windows: {total_pairs} pairs, "
        f"{tight_pairs} jointly saturated, "
        f"{disjoint_local_witnesses} six-blocker witness incidences"
    )


if __name__ == "__main__":
    lazy_bridge_fixture()
    integer_fixtures()
    overlapping_window_fixtures()
