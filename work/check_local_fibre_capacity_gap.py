"""Verify local capacities and long cross-fibre edges in integer examples."""

from collections import Counter
from functools import cache
from itertools import combinations, permutations, product
from math import isqrt


def capacity(width):
    conflicts = [
        sum(1 << j for j in range(width) if i != j and isqrt(abs(i - j)) ** 2 == abs(i - j))
        for i in range(width)
    ]

    @cache
    def search(available):
        if not available:
            return 0
        bit = available & -available
        pivot = bit.bit_length() - 1
        rest = available ^ bit
        return max(search(rest), 1 + search(rest & ~conflicts[pivot]))

    return search((1 << width) - 1)


def local_windows():
    period, quotient_width = 25, 12
    base = (0, 2)
    assert len(base) == capacity(3)
    labels = (0, 6, 12, 18)
    shifts = (0, 3, 6, 9)
    points = {label + period * (shift + site)
              for label, shift in zip(labels, shifts) for site in base}
    width = period * quotient_width
    assert all(0 <= site < width for site in points)
    assert len(points) == capacity(18)
    roots = sorted({1, 2, 3, *range(5, isqrt(width - 1) + 1, 5)})
    caps = [capacity(length) for length in range(1, 18)]
    checks = 0
    for root in roots:
        step = root**2
        for start in range(width):
            length_bound = min(17, 1 + (width - 1 - start) // step)
            count = 0
            for index in range(length_bound):
                count += start + step * index in points
                assert count <= caps[index]
                checks += 1
    assert all((a, b) in set(combinations(sorted(points), 2))
               and b - a == 9**2 for a, b in ((0, 81), (50, 131)))
    return checks


def edge_moments():
    period = 25
    left_label, right_label = 0, 6
    support = (0, 2, 5, 7)
    roots = (34, 59, 84)
    square_values = {root**2 for root in roots}
    lags = [(root**2 - right_label + left_label) // period for root in roots]
    assert all(period * lag + right_label - left_label in square_values for lag in lags)
    possible = sorted({lag + left - right for lag in lags for left, right in product(support, repeat=2)})
    by_root_difference = Counter(left - right for left, right in permutations(lags, 2))
    match_edges = degrees_squared = 0
    for shift in possible:
        edges = sorted(
            (left, right)
            for left, right in product(support, repeat=2)
            if period * (shift + right - left) + right_label - left_label in square_values
        )
        left_degree = Counter(left for left, _ in edges)
        right_degree = Counter(right for _, right in edges)
        match_edges += len(edges)
        degrees_squared += sum(value**2 for value in left_degree.values())
        degrees_squared += sum(value**2 for value in right_degree.values())
    size = len(support)
    off_diagonal = size * sum(by_root_difference[left - right]
                              for left, right in permutations(support, 2))
    assert match_edges == size**2 * len(roots)
    assert degrees_squared == 2 * (match_edges + off_diagonal)
    return len(possible), match_edges, degrees_squared


if __name__ == "__main__":
    checks = local_windows()
    shifts, edges, moments = edge_moments()
    print(f"{checks} short root or same-fibre window checks; two disjoint long edges.")
    print(f"{shifts} translation differences, {edges} edges and degree-square sum {moments}.")
