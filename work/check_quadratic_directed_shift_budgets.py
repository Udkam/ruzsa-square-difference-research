from collections import Counter
from math import isqrt

from check_directed_class_path_covers import path_covers, two_layers
from check_stable_thin_wing_square_cuts import exact_intervals, maximum_matching


def divisor_count(value):
    return sum(1 if d * d == value else 2
               for d in range(1, isqrt(value) + 1) if value % d == 0)


def counts_by_pair(points, tables):
    occurrences = Counter()
    backward = Counter()
    for shift, graph in tables.items():
        for a in points:
            for b in graph[a]:
                occurrences[a, b] += 1
                if a > b + shift:
                    backward[a, b] += 1
    for (a, b), count in occurrences.items():
        assert a - b != 1
        cap = divisor_count(abs(a - b - 1))
        assert count <= 2 * cap
        assert backward[a, b] <= cap
    return backward, len(occurrences)


def directed_budgets(width, points, tables, root, capacities, repeat_limit):
    modulus = root * root
    groups = [sorted(a for a in points if a % modulus == c) for c in range(modulus)]
    assign = {h: maximum_matching(graph) for h, graph in tables.items()}
    deficit = 0
    chosen = []
    for shift, matching in assign.items():
        deficit += len(points) - len(matching)
        assert len(points) - len(matching) <= capacities[width + shift] - capacities[width]
        for a, targets in tables[shift].items():
            assert all(a > b + shift for b in targets if a % modulus == b % modulus)
        chosen.extend(matching)
    cross = [(a, b) for a, b in chosen if a % modulus != b % modulus]
    within = [(a, b) for a, b in chosen if a % modulus == b % modulus]
    prefix_checks = 0
    for limit in range(1, max(map(len, groups)) + 1):
        length = [min(len(group), limit) for group in groups]
        for offset in (0, 1, 2):
            lengths = [max(0, r - int(i % 3 == offset)) for i, r in enumerate(length)]
            prefixes = {a for group, r in zip(groups, lengths) for a in group[:r]}
            suffixes = {a for group, r in zip(groups, lengths) if r for a in group[-r:]}
            budget = len(tables) * sum(lengths) - deficit
            budget -= repeat_limit * sum(r * (r - 1) // 2 for r in lengths)
            assert sum(a in prefixes for a, _ in cross) >= budget
            assert sum(b in suffixes for _, b in cross) >= budget
            prefix_checks += 2
    band_checks = 0
    fibre_width = (width + modulus - 1) // modulus
    for window in range(1, fibre_width + 1):
        short = sum(a - b < modulus * window for a, b in within)
        assert short <= len(points) * repeat_limit * capacities[window]
        assert len(within) - short <= (width - 1) // (modulus * window) * (len(cross) + deficit)
        assert (1 + (width - 1) // (modulus * window)) * (len(cross) + deficit) >= (
            len(points) * (len(tables) - repeat_limit * capacities[window])
        )
        band_checks += 1
    return prefix_checks, band_checks


def plateau_fixture(capacities):
    width = 23
    points = {0, 2, 5, 7, 10, 12, 15, 17, 20, 22}
    tables = {h: two_layers(points, h) for h in (2, 5)}
    assert len(points) == capacities[width] == capacities[width + 5] == 10
    assert all(isqrt(a - b) ** 2 != a - b for a in points for b in points if a > b)
    backward, _ = counts_by_pair(points, tables)
    modulus = 9
    same = [n for (a, b), n in backward.items() if (a - b) % modulus == 0]
    assert max(same) == 1
    counts = Counter(x % modulus for x in points)
    prefix_budget = sum(2 * n - n * (n - 1) // 2 for n in counts.values())
    path_budget = sum(sum(path_covers(points, graph, modulus)) for graph in tables.values())
    separate_cut_budget = sum(
        max(sum(z - h <= x < z and x % modulus == r for x in points)
            for z in range(width + h + 1))
        for h in tables for r in range(modulus)
    )
    assert (prefix_budget, path_budget, separate_cut_budget) == (19, 19, 18)
    assert {item for item in backward if (item[0] - item[1]) % modulus == 0} == {(20, 2)}
    assert 2 in tables[2][20]
    remainder = {a: neighbours - {2} for a, neighbours in tables[2].items() if a != 20}
    assert len(maximum_matching(remainder)) == 9
    assert len(maximum_matching(tables[5])) == 10


def check_true_capacities(capacities, hosts):
    pair_checks = prefix_checks = band_checks = 0
    for width in range(9, 83):
        points = hosts[width]
        divisor_limit = max(divisor_count(value) for value in range(1, width + 1))
        for prime in (3, 5, 7, 11):
            squares = {r * r % prime for r in range(prime)}
            tables = {}
            for t in range(1, isqrt(len(capacities) - width - 2) + 1):
                shift = t * t + 1
                if shift % prime not in squares:
                    tables[shift] = two_layers(points, shift)
            if not tables:
                continue
            _, checked = counts_by_pair(points, tables)
            pair_checks += checked
            for root in (prime, 2 * prime):
                prefixes, bands = directed_budgets(
                    width, points, tables, root, capacities, divisor_limit
                )
                prefix_checks += prefixes
                band_checks += bands
    return pair_checks, prefix_checks, band_checks


def check_single_pair_barrier():
    checked = 0
    for width in (8192, 65536, 262144, 1048576):
        bound = isqrt(width // 2 - 1)
        for prime in (3, 7):
            if bound < 2 * prime * prime:
                continue
            modulus = prime * prime
            squares = {r * r % prime for r in range(prime)}
            shifts = [h for h in range(1, min(width // 2, 317)) if h % prime not in squares]
            occurrences = Counter()
            for h in shifts:
                possible = {h + r * r for r in range(1, bound + 1) if (h + r * r) % modulus == 0}
                assert len(possible) >= bound // modulus
                excluded = {d for d in possible if isqrt(d) ** 2 == d}
                assert len(excluded) <= divisor_count(h)
                occurrences.update(possible - excluded)
            distance, reuse = max(occurrences.items(), key=lambda item: item[1])
            assert distance < width and distance % modulus == 0 and isqrt(distance) ** 2 != distance
            assert reuse * (width // modulus) >= sum(occurrences.values())
            checked += 1
    return checked


if __name__ == "__main__":
    capacities, hosts = exact_intervals(85)
    plateau_fixture(capacities)
    pairs, prefixes, bands = check_true_capacities(capacities, hosts)
    print(f"{pairs} ordered-pair reuse checks, {prefixes} directed prefix/suffix budgets")
    print(f"{bands} physical CRT band budgets using exact D(U)")
    print(f"{check_single_pair_barrier()} exact pair-reuse barriers for arbitrary subfamilies")
    print("I23 plateau: 19 joint cross-fibre edges versus 18 separately optimized cut demands")
