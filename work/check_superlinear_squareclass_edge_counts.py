"""Check the paired rows and root-edge moments on exact finite low seeds."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import isqrt

from check_first_square_capacity_increment import clique_search
from check_record_middle_digit_roots import capacities_from_ends, points


def divisor_counts(limit):
    counts = [0] * (limit + 1)
    for divisor in range(1, limit + 1):
        for multiple in range(divisor, limit + 1, divisor):
            counts[multiple] += 1
    return counts


def square(value):
    return isqrt(value) ** 2 == value


def paired_rows(seed, length, coefficient, prime):
    stride = prime ** 2
    quotients = {
        coefficient * (2 * root + stride * root ** 2)
        for root in range(1, isqrt(5 * length // (coefficient * stride)) + 1)
        if 3 * length <= coefficient * (2 * root + stride * root ** 2) <= 5 * length
    }
    assert quotients

    edges_by_shift = {shift: set() for shift in range(2 * length, 6 * length + 1)}
    for left, right, quotient in product(seed, seed, quotients):
        shift = quotient + left - right
        assert (left, right) not in edges_by_shift[shift]
        edges_by_shift[shift].add((left, right))

    edge_counts = {shift: len(edges) for shift, edges in edges_by_shift.items()}
    assert sum(edge_counts.values()) == len(seed) ** 2 * len(quotients)
    second_moments = {}
    for shift, edges in edges_by_shift.items():
        degree_left = Counter(left for left, right in edges)
        degree_right = Counter(right for left, right in edges)
        second_moments[shift] = sum(value ** 2 for value in degree_left.values())
        second_moments[shift] += sum(value ** 2 for value in degree_right.values())
    divisor_bound = max(divisor_counts(stride * length))
    forks = sum(second_moments.values()) - 2 * sum(edge_counts.values())
    assert forks <= 4 * divisor_bound * len(seed) ** 3

    mean_edges = Fraction(sum(edge_counts.values()), len(edges_by_shift))
    mean_second = Fraction(sum(second_moments.values()), len(edges_by_shift))
    eligible = [shift for shift, size in edge_counts.items() if size >= mean_edges / 2]
    shift = max(eligible, key=lambda value: Fraction(edge_counts[value] ** 2, second_moments[value]))
    assert Fraction(edge_counts[shift] ** 2, second_moments[shift]) >= mean_edges ** 2 / (4 * mean_second)

    first = {stride * x for x in seed}
    second = {coefficient + stride * (shift + y) for y in seed}
    checked_edges = set()
    for x, y in product(seed, seed):
        gap = coefficient + stride * (shift + y - x)
        if gap % coefficient or not square(gap // coefficient):
            continue
        root = isqrt(gap // coefficient)
        if root % stride == 1 and shift + y - x in quotients:
            checked_edges.add((x, y))
    assert checked_edges == edges_by_shift[shift]

    matched_left, matched_right = set(), set()
    for x, y in checked_edges:
        if x not in matched_left and y not in matched_right:
            matched_left.add(x)
            matched_right.add(y)
    assert len(matched_left) >= Fraction(len(checked_edges) ** 2, 2 * second_moments[shift])
    return first | second, len(checked_edges), len(matched_left), len(edges_by_shift), forks


if __name__ == "__main__":
    menu = {2: 2, 3: 3, 6: 2, 7: 7, 10: 2, 22: 2}
    adjacency, cliques, extendable = clique_search(97)
    capacities = capacities_from_ends(97, adjacency, extendable)
    addresses = [sum(digit * 4 ** index for index, digit in enumerate(word)) for word in product((0, 2), repeat=3)]
    assert all(not square((a - b) % 64) for a, b in product(addresses, repeat=2) if a != b)

    checked_shifts = total_edges = total_matching = 0
    for length in (93, 97):
        seed = points(next(cliques((1 << length) - 1, capacities[length])))
        planted = set()
        for address, (coefficient, prime) in zip(addresses, menu.items()):
            row, edges, matching, shifts, _ = paired_rows(seed, length, coefficient, prime)
            located = {address + 64 * x for x in row}
            assert planted.isdisjoint(located)
            planted.update(located)
            checked_shifts += shifts
            total_edges += edges
            total_matching += matching
        assert all(not square(abs(a - b)) for a, b in combinations(planted, 2))

    _, _, _, _, forks = paired_rows((0, 124), 130, 2, 2)
    assert forks == 8
    print("Verified candidate shifts, selected true edges, matching edges", checked_shifts, total_edges, total_matching)
    print("Verified ordered two-edge forks on the separate two-point seed", forks)
