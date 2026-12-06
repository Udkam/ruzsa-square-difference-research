"""Check the parity-block sampling identities in physical translate unions."""

from collections import defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import isqrt

from check_stable_thin_wing_square_cuts import exact_intervals


def square(gap):
    return gap > 0 and isqrt(gap) ** 2 == gap


def maximal_matching_vertices(edges):
    used = set()
    for x, y in edges:
        if x not in used and y not in used:
            used.update((x, y))
    assert all(x in used or y in used for x, y in edges)
    return used


def block_samples(points, origin, width, template):
    blocks = defaultdict(set)
    for x in points:
        blocks[(x - origin) // width].add(x)
    shifts = range(1 - width, width)
    options = {}
    for i, block in blocks.items():
        start = origin + i * width
        options[i] = [block.intersection(start + x + h for x in template) for h in shifts]
        for sample in options[i]:
            assert not any(square(abs(x - y)) for x, y in combinations(sample, 2))
        for x in block:
            assert sum(x in sample for sample in options[i]) == len(template)
    return blocks, options


def verify_expectations(points, origin, width, template, enumerate_outcomes=False):
    blocks, options = block_samples(points, origin, width, template)
    p = Fraction(len(template), 2 * (2 * width - 1))
    eligible = 0
    for i, j in combinations(sorted(blocks), 2):
        if i % 2 != j % 2:
            continue
        for x, y in product(blocks[i], blocks[j]):
            assert y - x > width
            if square(y - x):
                eligible += 1
    selected_edges = 2 * p * p * eligible
    if enumerate_outcomes:
        expected_size, expected_edges = Fraction(), Fraction()
        for parity in (0, 1):
            active = [opts for i, opts in options.items() if i % 2 == parity]
            weight = Fraction(1, 2 * (2 * width - 1) ** len(active))
            for outcome in product(*active):
                sample = set().union(*outcome)
                edges = [
                    (x, y) for x, y in combinations(sample, 2) if square(abs(x - y))
                ]
                assert all(abs(x - y) >= width for x, y in edges)
                expected_size += weight * len(sample)
                expected_edges += weight * len(edges)
        assert expected_size == p * len(points)
        assert expected_edges == selected_edges
    return p, selected_edges


def verify_support(capacities, hosts, n, q, layers, width, origin):
    step = q * q
    bound = n + step * max(layers)
    a = hosts[n]
    points = {x + step * i for x, i in product(a, layers)}
    multiplicities = [sum(x - step * i in a for i in layers) for x in points]
    assert max(multiplicities) <= capacities[max(layers) + 1]
    assert len(points) * max(multiplicities) >= len(a) * len(layers)
    if q == 1 and tuple(range(len(layers))) == layers:
        ordered = sorted(a)
        assert len(points) == len(layers) + sum(
            min(len(layers), y - x) for x, y in zip(ordered, ordered[1:])
        )
    p, expected_edges = verify_expectations(
        points, origin, width, hosts[width], enumerate_outcomes=bound <= 12
    )

    long_edges = [
        (x, y) for x, y in combinations(sorted(points), 2)
        if y - x >= width and square(y - x)
    ]
    used = maximal_matching_vertices(long_edges)
    assert p * (len(points) - len(used)) <= capacities[bound]
    assert expected_edges <= 2 * p * p * len(long_edges)
    upper = min(2 * width + 1, bound)
    band_edges = [(x, y) for x, y in long_edges if y - x < upper]
    band_used = maximal_matching_vertices(band_edges)
    blocks = (bound + upper - 1) // upper
    assert p * (len(points) - len(band_used)) <= blocks * capacities[upper]
    print(
        f"N={n}, B={bound}, T={width}, |V|={len(points)}, D(B)={capacities[bound]}, "
        f"long edges={len(long_edges)}, maximal match={len(used)//2}, "
        f"band match={len(band_used)//2}, mean kept edges={expected_edges}"
    )


def main():
    capacities, hosts = exact_intervals(63)
    for n, q, layers, width, origin in [
        (8, 1, (0, 1, 2), 1, 0),
        (8, 1, (0, 1, 2), 3, -1),
        (23, 1, tuple(range(12)), 4, 1),
        (58, 1, (0, 1, 3, 5), 5, -2),
        (58, 2, (0, 1), 7, 2),
    ]:
        verify_support(capacities, hosts, n, q, layers, width, origin)


if __name__ == "__main__":
    main()
