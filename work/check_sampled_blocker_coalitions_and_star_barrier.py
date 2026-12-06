"""Check full-blocker sampling and genuine remote square-star obstructions."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import isqrt

from check_first_square_capacity_increment import clique_search
from check_record_middle_digit_roots import capacities_from_ends, points, square_edges
from check_three_window_square_blockers import is_square_distance


def blocker_sets(host, width):
    return [tuple(x for x in host if is_square_distance(x, y))
            for y in range(width) if y not in host]


def verify_sampling(host, label, relevant, keep_whole=True):
    weights = Counter(map(label, host))
    groups = tuple(sorted(weights))
    requirements = [frozenset(map(label, neighbors)) for neighbors in relevant]
    summed_remaining = 0
    for membership in product((False, True), repeat=len(groups)):
        sampled = {group for group, kept in zip(groups, membership) if kept}
        events = [(neighbors, groups_y) for neighbors, groups_y in zip(relevant, requirements)
                  if groups_y <= sampled]
        if keep_whole:
            removed = {min(groups_y, key=weights.__getitem__) for _, groups_y in events}
            survivors = {x for x in host if label(x) in sampled - removed}
        else:
            removed = {neighbors[0] for neighbors, _ in events}
            survivors = {x for x in host if label(x) in sampled and x not in removed}
        assert all(not set(neighbors) <= survivors for neighbors in relevant)
        summed_remaining += len(survivors)
    expected_loss = sum(Fraction(min(weights[group] for group in groups_y) if keep_whole else 1,
                                 2 ** len(groups_y))
                        for groups_y in requirements)
    assert Fraction(summed_remaining, 2 ** len(groups)) >= Fraction(len(host), 2) - expected_loss
    assert requirements
    return len(requirements), 2 ** len(groups)


def verify_modular_sampling(host, width, prime):
    relevant = []
    for y in range(width):
        if y in host:
            continue
        neighbors = tuple(x for x in host if is_square_distance(x, y))
        if len(neighbors) < 3 or neighbors[0] < y < neighbors[-1]:
            continue
        distance = min(abs(y - neighbors[0]), abs(y - neighbors[-1]))
        if 4 * prime * prime * distance <= (neighbors[-1] - neighbors[0] + 1) ** 2:
            continue
        occupancy = Counter(x % prime for x in neighbors)
        assert max(occupancy.values()) <= 2
        relevant.append(neighbors)
    if not relevant:
        return 0, 0
    return verify_sampling(host, lambda x: x % prime, relevant, keep_whole=False)


def verify_star_packet(prime, width, source):
    base = isqrt(2 * width - 1) + 1
    if base % prime == 0:
        base += 1
    roots = [base + prime * t for t in range(prime)]
    apex = roots[-1] ** 2
    low = [apex - r * r for r in roots]
    rows = [tuple(prime * prime * x + c for c in low) for x in source]
    host = sorted({x for row in rows for x in row})
    assert len(host) == len(source) * prime and 0 <= host[0] <= host[-1] < width
    assert not square_edges(host)
    assert all((b - a) % prime == 0 and (b - a) % (prime * prime) != 0
               for a, b in combinations(low, 2))
    for x, row in zip(source, rows):
        y = apex + prime * prime * x
        assert 2 * width <= y < 6 * width
        assert all(is_square_distance(y, z) for z in row)
        assert all(abs(a - b) > isqrt(width) for a, b in combinations(row, 2))
    return prime, len(rows), len(host)


if __name__ == "__main__":
    adjacency, cliques, exists = clique_search(97)
    capacity = capacities_from_ends(97, adjacency, exists)
    block_checks = modular_checks = outcomes = 0
    for width in (13, 23, 35, 48):
        host = points(next(cliques((1 << width) - 1, capacity[width])))
        for cell in (3, 4, 5):
            label = lambda x: x // cell
            relevant = [neighbors for neighbors in blocker_sets(host, width) if len(set(map(label, neighbors))) >= 3]
            if relevant:
                cases, samples = verify_sampling(host, label, relevant)
                block_checks += cases
                outcomes += samples
        for prime in (3, 5, 7):
            cases, samples = verify_modular_sampling(host, width, prime)
            modular_checks += cases
            outcomes += samples
    assert block_checks and modular_checks
    print("Actual blocker sampling checks", block_checks, modular_checks, outcomes)

    exact_source = points(next(cliques((1 << 83) - 1, capacity[83])))
    short_source = points(next(cliques((1 << 35) - 1, capacity[35])))
    print("Actual remote square-star packets", [verify_star_packet(3, 1500, exact_source),
          verify_star_packet(5, 64000, short_source), verify_star_packet(7, 500000, short_source)])
