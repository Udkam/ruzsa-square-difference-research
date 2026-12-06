"""Verify sharp two-row spacing and enumerate its small-width values."""

from itertools import combinations
from math import isqrt

from check_first_square_capacity_increment import clique_search
from check_record_middle_digit_roots import capacities_from_ends, points


def square(value):
    return isqrt(value) ** 2 == value


def universal(width, start):
    assert start >= width > 0
    for root in range(isqrt(start - width) + 1, isqrt(start + width - 1) + 1):
        residual = abs(root * root - start)
        if residual == 0 or not square(residual):
            return False
    return True


def mod_four_witness(start):
    root = isqrt(start)
    if start % 4 in (0, 3):
        root -= root % 2 == 0
    else:
        root += 2 - root % 2
    difference = abs(root * root - start)
    assert root > 0 and difference % 4 in (2, 3)
    assert max(0, difference - 4) ** 2 < 16 * start
    return difference


def constructed_rows(k):
    assert k >= 5 and k % 2
    b = (k * k - 9) // 8
    a = b + 2
    center = a * a + b * b
    start = center * center + k * k
    width = 4 * center + 4 - k * k
    assert k * k == 2 * (a * a - b * b) + 1
    assert [(center + step)**2 - start for step in (-1, 0, 1)] == [-(2*a)**2, -k*k, (2*b)**2]
    assert universal(width, start)
    assert not universal(width + 1, start)
    return width, start


def min_spacing(width):
    k = 5
    bound, end = constructed_rows(k)
    while width > bound:
        k += 2
        bound, end = constructed_rows(k)
    for start in range(width, end + 1):
        if universal(width, start):
            assert 16 * start >= max(0, width - 4)**2
            return start
    raise AssertionError("explicit placement not found")


def check_exact_host(width, universal_start):
    adjacency, cliques, exists = clique_search(width)
    size = capacities_from_ends(width, adjacency, exists)[width]
    host = points(next(cliques((1 << width) - 1, size)))
    differences = {y - x for x in host for y in host}
    earliest = next(h for h in range(width, universal_start + 1)
                    if all(not square(h + difference) for difference in differences))
    combined = sorted(set(host) | {earliest + x for x in host})
    assert len(combined) == 2 * size
    assert all(not square(y - x) for x, y in combinations(combined, 2))
    return width, size, earliest, universal_start


if __name__ == "__main__":
    for start in range(1, 200001):
        mod_four_witness(start)
    for k in range(5, 160, 2):
        constructed_rows(k)
    minima = {width: min_spacing(width) for width in range(1, 193)}
    print("Mod-four witnesses, explicit constructions, exact minima:", 200000, 78, len(minima))
    print("Exact minima at selected widths:", [(u, minima[u]) for u in (10, 23, 35, 59, 100, 192)])
    print("Untouched exact seed against universal threshold:", check_exact_host(23, minima[23]))
