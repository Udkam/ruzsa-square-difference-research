"""Check labelled conflicts and neighbourhood budgets on exact integer plateaus."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import isqrt

from check_stable_thin_wing_square_cuts import exact_intervals, maximum_matching


def square(gap):
    return isqrt(gap) ** 2 == gap


def layer_capacity(layers):
    for size in range(len(layers), 0, -1):
        if any(
            all(not square(j - i) for i, j in combinations(subset, 2))
            for subset in combinations(layers, size)
        ):
            return size


def check_plateau(capacities, points, n, q, layers):
    width = n + q * q * max(layers)
    size = capacities[n]
    assert len(points) == capacities[width] == size
    assert all(not square(abs(a - b)) for a, b in combinations(points, 2))
    multiplicity = layer_capacity(layers)
    assert multiplicity <= capacities[max(layers) + 1]
    physical = {(i, a): a + q * q * i for i, a in product(layers, points)}
    assert max(Counter(physical.values()).values()) <= multiplicity
    neighbours = {label: set() for label in physical}
    total, equal = 0, 0
    for i, j in combinations(layers, 2):
        match_edges = {a: set() for a in points}
        collisions = 0
        for a, b in product(points, repeat=2):
            v, u = (i, a), (j, b)
            gap = abs(physical[v] - physical[u])
            if square(gap):
                neighbours[v].add(u)
                neighbours[u].add(v)
                match_edges[a].add(b)
                collisions += gap == 0
        count = sum(map(len, match_edges.values()))
        assert len(maximum_matching(match_edges)) == size
        assert collisions <= size
        total += count
        equal += collisions
    assert sum(map(len, neighbours.values())) == 2 * total

    divisor_count = [0] * width
    for divisor in range(1, width):
        for d in range(divisor, width, divisor):
            divisor_count[d] += 1
    closed = [{y for y in range(width) if square(abs(x - y))} for x in range(width)]
    for x, y in combinations(range(width), 2):
        assert len(closed[x] & closed[y]) <= 6 * divisor_count[y - x]
    codegree = 6 * max(divisor_count)
    for v, local in neighbours.items():
        copied = {u for u in local if physical[v] == physical[u]}
        assert len(copied) < multiplicity
        ordered = 0
        for u in local:
            internal = len(local & neighbours[u])
            assert internal <= (len(local) if u in copied else codegree * multiplicity)
            ordered += internal
        assert ordered <= (1 + codegree) * multiplicity * len(local)

    pairs = len(layers) * (len(layers) - 1) // 2
    print(
        f"[{n}, {width}], q={q}, k={len(layers)}, D={size}, m={multiplicity}: "
        f"mean edges={Fraction(total, pairs)}, "
        f"positive={Fraction(total - equal, pairs)}, equal={Fraction(equal, pairs)}"
    )


def main():
    capacities, hosts = exact_intervals(89)
    fixtures = [
        (8, 1, (0, 1, 2)),
        (58, 1, (0, 1, 2, 3, 4, 5)),
        (58, 1, (0, 1, 3, 5)),
        (87, 1, (0, 1, 2)),
        (58, 2, (0, 1)),
    ]
    for n, q, layers in fixtures:
        check_plateau(capacities, hosts[n], n, q, layers)


if __name__ == "__main__":
    main()
