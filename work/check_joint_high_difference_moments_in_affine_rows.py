"""Recompute exact affine row quotas, weighted moments and adaptive cover sizes."""

from collections import Counter
from functools import lru_cache
from itertools import combinations, product
from math import isqrt

from check_first_square_capacity_increment import clique_search
from check_shared_blockers_in_square_leaf_coalitions import independent, positive_square_difference


QUOTA_LOW = (2, 4, 7, 9, 12, 14, 17, 19, 22, 24)
QUOTA_HIGH = (0, 3, 6, 8, 11, 13, 18, 21, 23, 26)
ADAPTIVE_LOW = (0, 5, 8, 13, 15, 18, 20, 23, 26, 28)
ADAPTIVE_HIGH = (6, 8, 11, 13, 16, 18, 21, 23, 26, 28)


def row_edges(x, z, high, step):
    return tuple((b, c) for b, c in product(high, repeat=2)
                 if positive_square_difference(x + step * b, z + step * c))


def check_quota_fixture():
    edges_left = row_edges(2, 14, QUOTA_HIGH, 49)
    edges_outer = row_edges(2, 22, QUOTA_HIGH, 49)
    edges_right = row_edges(14, 22, QUOTA_HIGH, 49)
    supports = tuple(map(set, combinations(QUOTA_HIGH, 7)))
    pair_counts = []
    for expected, edges in zip((5, 6, 5), (edges_left, edges_outer, edges_right)):
        assert len({b for b, _ in edges}) == len({c for _, c in edges}) == len(edges) == expected
        pair_counts.append(sum(not any(b in L and c in R for b, c in edges)
                               for L, R in product(supports, repeat=2)))
    assert pair_counts == [130, 20, 130]

    forced_sizes = Counter()
    for choice in combinations(edges_outer, 3):
        omitted_left = {b for b, _ in choice}
        omitted_right = {c for b, c in edges_outer if (b, c) not in choice}
        forced = ({c for b, c in edges_left if b not in omitted_left}
                  | {b for b, c in edges_right if c not in omitted_right})
        forced_sizes[len(forced)] += 1
    assert forced_sizes == {6: 10, 7: 10}
    print("Exact three-row 70% quotas: all pairs feasible, the middle row can keep at most 4.")


def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit
        mask ^= bit


def minimum_vertex_cover(adjacency):
    @lru_cache(None)
    def solve(mask):
        forced = 0
        while mask:
            discard = 0
            for bit in bits(mask):
                neighbours = adjacency[bit.bit_length() - 1] & mask
                if not neighbours:
                    discard = bit
                    break
                if neighbours.bit_count() == 1:
                    discard = neighbours
                    forced += 1
                    break
            if not discard:
                break
            mask ^= discard
        if not mask:
            return forced

        seen = 0
        fringe = mask & -mask
        while fringe:
            bit = fringe & -fringe
            fringe ^= bit
            seen |= bit
            fringe |= adjacency[bit.bit_length() - 1] & mask & ~seen
        if seen != mask:
            return forced + solve(seen) + solve(mask ^ seen)

        pivot = max(bits(mask), key=lambda bit: (adjacency[bit.bit_length() - 1] & mask).bit_count())
        neighbours = adjacency[pivot.bit_length() - 1] & mask
        include = 1 + solve(mask ^ pivot)
        exclude = neighbours.bit_count() + solve(mask ^ neighbours ^ pivot)
        return forced + min(include, exclude)

    return solve((1 << len(adjacency)) - 1)


def graph_data(low, high, step, root_floor=0, antipodal=False):
    vertices = tuple(product(low, high))
    adjacency = [0] * len(vertices)
    records = []
    for u, v in combinations(range(len(vertices)), 2):
        x, b = vertices[u]
        z, c = vertices[v]
        h = abs(c - b)
        distance = abs((z - x) + step * (c - b))
        if h == 0 or (antipodal and (h % 2 or isqrt(h // 2) ** 2 != h // 2)):
            continue
        root = isqrt(distance)
        if root <= root_floor or root * root != distance:
            continue
        adjacency[u] |= 1 << v
        adjacency[v] |= 1 << u
        records.append((u, v, h))
    return vertices, adjacency, records


def check_moments(low, high, step, root_floor=0, antipodal=False):
    vertices, adjacency, records = graph_data(low, high, step, root_floor, antipodal)
    degree = Counter()
    high_differences = set()
    squared_weight = 0
    for u, v, h in records:
        weight = 1 + h % 3
        degree[u] += weight
        degree[v] += weight
        squared_weight += weight * weight
        high_differences.update((h, -h))
    rows = {}
    columns = {}
    for h in high_differences:
        rows[h] = Counter(x for x, z in product(low, repeat=2)
                          if (root := isqrt(abs(step * h + z - x))) > root_floor
                          and root * root == abs(step * h + z - x))
        columns[h] = {b for b in high if b + h in high}
    factored_moment = sum((1 + abs(h) % 3) * (1 + abs(k) % 3)
                          * sum(rows[h][x] * rows[k][x] for x in low)
                          * len(columns[h] & columns[k])
                          for h, k in product(high_differences, repeat=2))
    assert factored_moment == sum(d * d for d in degree.values())
    line = sum((1 + h % 3) * (degree[u] + degree[v] - (1 + h % 3)) for u, v, h in records)
    assert line == factored_moment - squared_weight
    if antipodal:
        for h in {h for _, _, h in records}:
            endpoints = [u for a, b, shift in records if shift == h for u in (a, b)]
            assert len(endpoints) == len(set(endpoints))
    return vertices, adjacency, records


def check_adaptive_fixture():
    for q, expected_edges, expected_cover in ((6, 104, 45), (7, 125, 44)):
        _, adjacency, records = check_moments(ADAPTIVE_LOW, ADAPTIVE_HIGH, q * q)
        _, _, filtered = check_moments(ADAPTIVE_LOW, ADAPTIVE_HIGH, q * q, q * q // 2, True)
        assert filtered
        assert len(records) == expected_edges
        cumulative = 0
        for count, degree in enumerate(sorted((mask.bit_count() for mask in adjacency), reverse=True), 1):
            cumulative += degree
            if cumulative >= expected_edges:
                break
        assert count == 33
        assert minimum_vertex_cover(adjacency) == expected_cover
        print(f"q={q}: {expected_edges} true edges, top-degree bound 33, exact deletion {expected_cover}.")


def check():
    _, _, extendable = clique_search(29)
    assert not extendable((1 << 29) - 1, 11)
    for host, width in ((QUOTA_LOW, 25), (QUOTA_HIGH, 27),
                        (ADAPTIVE_LOW, 29), (ADAPTIVE_HIGH, 29)):
        assert len(host) == 10 and all(0 <= x < width for x in host) and independent(host)
    check_quota_fixture()
    check_adaptive_fixture()


if __name__ == "__main__":
    check()
