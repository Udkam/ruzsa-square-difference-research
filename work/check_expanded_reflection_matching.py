"""Exact capacities, long-edge deficits, and separated prime-square centers."""

from collections import Counter
from math import isqrt

from check_complete_window_coupling_hall_deficit import maximum_matching
from check_first_square_capacity_increment import clique_search
from check_record_middle_digit_roots import capacities_from_ends, points


def rows(host, center, cutoff=None):
    result = []
    for x in host:
        neighbors = []
        for z in host:
            displacement = center - z - x
            if cutoff is not None and displacement < cutoff:
                continue
            distance = abs(displacement)
            if isqrt(distance) ** 2 == distance:
                neighbors.append(z)
        result.append(neighbors)
    return result


def check_displacement(host, width, capacities):
    size = len(host)
    drift = (width - 1) * size - 2 * sum(host)
    assert drift >= 0 and size == capacities[width]
    cases = 0
    for shift in range(1, min(21, len(capacities) - width)):
        center = width + shift - 1
        growth = capacities[center + 1] - size
        unmatched = size - maximum_matching(rows(host, center))
        assert 0 <= unmatched <= growth
        for cutoff in sorted({1, max(1, shift // 3), shift}):
            long_edges = maximum_matching(rows(host, center, cutoff))
            debit = center - cutoff + 1
            demand = (shift - cutoff + 1) * size + drift
            assert debit * (unmatched + long_edges) >= demand + 2 * sum(host[:unmatched])
            assert debit * (growth + long_edges) >= demand
            cases += 1
    return cases


def check_prime_phase_family(host, width, prime, phases, capacities):
    modulus = prime**2
    assert 2 * isqrt(width + max(phases) - 1) < modulus
    assert len({t % modulus for t in phases}) == 1
    old_colors = {}
    root_loads = Counter()
    individual_capacity = capacities[(width + modulus - 1) // modulus]
    for shift in phases:
        center = width + shift - 1
        edges = set()
        for x in host:
            for z in host:
                distance = center - x - z
                if z == x or distance < 4:
                    continue
                root = isqrt(distance)
                if root**2 != distance or root % prime == 0:
                    continue
                edges.add(tuple(sorted((x, z))))
                root_loads[x, root] += 1
        assert edges and not old_colors.keys() & edges
        old_colors.update({edge: shift for edge in edges})
    assert max(root_loads.values()) <= individual_capacity
    return len(old_colors), len(root_loads), max(root_loads.values())


if __name__ == "__main__":
    maximum_width = 97
    adjacency, cliques, exists = clique_search(maximum_width)
    capacities = capacities_from_ends(maximum_width, adjacency, exists)
    widths = (19, 23, 35, 38, 49, 56, 66, 73, 86)
    checked = 0
    for width in widths:
        hosts = (points(mask) for mask in cliques((1 << width) - 1, capacities[width]))
        early = min(hosts, key=lambda host: (sum(host), host))
        checked += check_displacement(early, width, capacities)

    centered = (0, 2, 5, 7, 10, 12, 15, 17, 20, 22)
    assert not any(isqrt(y - x) ** 2 == y - x
                   for i, x in enumerate(centered) for y in centered[i+1:])
    assert centered == tuple(22 - x for x in reversed(centered))
    assert (capacities[23], capacities[37], maximum_matching(rows(centered, 36, 4))) == (10, 11, 9)
    checked += check_displacement(centered, 23, capacities)
    prime_checks = check_prime_phase_family(centered, 23, 5, (1, 26, 51), capacities)
    print("Exact weighted displacement bounds:", checked)
    print("Distinct original pairs, endpoint/root groups, largest fibre load:", prime_checks)
