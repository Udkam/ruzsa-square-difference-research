"""Integer checks for composed true plateau matchings."""

from collections import Counter
from itertools import product
from math import isqrt

from check_directed_class_path_covers import two_layers
from check_stable_thin_wing_square_cuts import exact_intervals, maximum_matching


def divisors(n):
    assert n > 0
    return sum(1 + (d * d != n) for d in range(1, isqrt(n) + 1) if n % d == 0)


def is_signed_square(n):
    return isqrt(abs(n)) ** 2 == abs(n)


def first_gaps(total):
    return {
        sign * root * root
        for root in range(abs(total) + 1)
        for sign in (-1, 1)
        if is_signed_square(total - sign * root * root)
    }


def check_decompositions():
    for n in range(1, 257):
        direct = first_gaps(n)
        assert first_gaps(-n) == {-g for g in direct}
        assert len(direct) <= 6 * divisors(n)
    for m in range(1, 8):
        total = 4 ** m
        expected = {0, total}
        for power in range(1, m):
            small = 1 << power
            large = 1 << (2 * m - power)
            expected.update((((large + small) // 2) ** 2, -(((large - small) // 2) ** 2)))
        assert first_gaps(total) == expected
        assert len(expected) == 2 * m
    return 2 * 256 + 7


def check_compositions(capacities, hosts):
    endpoint_pairs = 0
    first_gap_cells = 0
    for width, total, step_root in product((12, 23, 31, 48, 58, 64, 73), (4, 9, 16), (1, 2, 3)):
        points = hosts[width]
        size = capacities[width]
        shifts = tuple(range(1, total, step_root * step_root))
        phase_cap = capacities[len(shifts)]
        counts = Counter()
        fixed_first_gap = Counter()
        for h in shifts:
            first = dict(maximum_matching(two_layers(points, h)))
            second = dict(maximum_matching(two_layers(points, total - h)))
            assert len(first) >= size - (capacities[width + h] - size)
            assert len(second) >= size - (capacities[width + total - h] - size)
            paths = [(a, b, second[b]) for a, b in first.items() if b in second]
            assert len(paths) >= len(first) + len(second) - size
            for a, b, c in paths:
                g1, g2 = b + h - a, c + total - h - b
                assert is_signed_square(g1) and is_signed_square(g2)
                assert g1 + g2 == c + total - a != 0
                counts[a, c] += 1
                fixed_first_gap[a, c, g1] += 1
        for (a, c), repetitions in counts.items():
            assert repetitions <= 6 * divisors(abs(c + total - a)) * phase_cap
            if total in (4, 16) and a == c:
                m = (total.bit_length() - 1) // 2
                assert repetitions <= 2 * m * phase_cap
        assert all(repetitions <= phase_cap for repetitions in fixed_first_gap.values())
        endpoint_pairs += len(counts)
        first_gap_cells += len(fixed_first_gap)
    return endpoint_pairs, first_gap_cells


def check_true_and_modular_returns(capacities):
    points = {0, 5, 7, 13, 15, 18, 20, 26, 28, 33, 39, 46, 52, 57, 59, 65, 70, 72, 78, 80, 83, 85}
    assert len(points) == capacities[86] == capacities[89] == 22
    assert all(not is_signed_square(a - b) for a in points for b in points if a != b)
    first = two_layers(points, 1)
    second = two_layers(points, 3)
    reversible = {(a, b) for a in points for b in first[a] if a in second[b]}
    assert reversible == {(15, 18), (80, 83)}
    for graph, forced in ((first, reversible), (second, {(b, a) for a, b in reversible})):
        sources = {a for a, _ in forced}
        targets = {b for _, b in forced}
        residual = {a: edges - targets for a, edges in graph.items() if a not in sources}
        assert len(maximum_matching(residual)) + len(forced) == 22
    modular = {0, 1, 3}
    assert all((a + 1 - a) % 4 in modular and (a + 3 - a) % 4 in modular for a in points)
    return len(reversible), len(points)


def check_return_scale_is_attainable(capacities, hosts):
    witnessed = 0
    for total in (4, 16, 64):
        points = {x - min(hosts[total]) for x in hosts[total]}
        scheduled = {}
        for h in range(1, total):
            graph = two_layers(points, h)
            forced = {}
            if total - h in points:
                forced[0] = total - h
            if h in points:
                forced[h] = 0
            assert all(b in graph[a] for a, b in forced.items())
            residual = {
                a: targets - set(forced.values())
                for a, targets in graph.items()
                if a not in forced
            }
            scheduled[h] = forced | dict(maximum_matching(residual))
            assert len(scheduled[h]) >= len(maximum_matching(graph)) - 2
        for b in points - {0}:
            assert scheduled[total - b][0] == b and scheduled[b][b] == 0
        witnessed += capacities[total] - 1
    return witnessed


if __name__ == "__main__":
    capacities, hosts = exact_intervals(89)
    endpoints, cells = check_compositions(capacities, hosts)
    actual, modular = check_true_and_modular_returns(capacities)
    print(f"{check_decompositions()} signed-square decomposition checks")
    print(f"{endpoints} composed endpoint multiplicities; {cells} exact first-gap phase cells")
    print(f"I86 exact plateau: at most {actual} true returns, attained; {modular} cyclic returns")
    print(f"{check_return_scale_is_attainable(capacities, hosts)} prescribed returns within two edges of maximum matching")
