"""Verify the full and restricted short-tail Hall witnesses."""

from itertools import combinations
from math import isqrt

from check_first_square_capacity_increment import clique_search


def square(value):
    return value > 0 and isqrt(value) ** 2 == value


def independent(points):
    return all(not square(right - left) for left, right in combinations(points, 2))


def verify_old(length, old):
    assert all(0 <= point < length for point in old)
    assert independent(old)
    _, _, exists = clique_search(length)
    assert not exists((1 << length) - 1, len(old) + 1)


def verify_palette(old, palette, expected):
    neighbors = {
        new_point: {old_point for old_point in old if square(new_point - old_point)}
        for new_point in palette
    }
    actual = {}
    for size in range(1, len(palette) + 1):
        for chosen in combinations(palette, size):
            if not independent(chosen):
                continue
            guards = set().union(*(neighbors[point] for point in chosen))
            if size > len(guards):
                actual[chosen] = size - len(guards)
    assert actual == expected
    return neighbors


def check_full_width():
    length, width = 31, 9
    assert width ** 3 <= length ** 2 < (width + 1) ** 3
    old = (0, 2, 8, 10, 13, 15, 20, 23, 28, 30)
    palette = tuple(range(length, length + width))
    verify_old(length, old)
    rows = verify_palette(old, palette, {(32, 34, 37, 39): 1})
    assert tuple(rows.values()) == (
        {15, 30}, {23, 28}, {8}, {30}, {10}, {0, 20}, {28}, {2, 13}, {23, 30},
    )
    print("D(31) = 10, full nine-position tail: unique positive gain, four points")


def check_natural_width():
    length, width = 107, 33
    assert width == isqrt(isqrt(length ** 3))
    old = (
        0, 2, 7, 13, 15, 21, 26, 28, 33, 39, 41, 47, 52, 54, 60, 65, 67, 73,
        78, 80, 86, 91, 93, 99, 104, 106,
    )
    palette = (108, 110, 113, 115, 134, 136)
    assert all(length <= point < length + width for point in palette)
    verify_old(length, old)
    rows = verify_palette(old, palette, {palette: 1})
    assert tuple(rows.values()) == (
        {99, 104}, {106}, {13, 104}, {15, 99, 106}, {13}, {15},
    )
    assert all(not square(112 - point) for point in old)
    print("D(107) = 26, natural-width tail: a six-point minimal positive palette")


if __name__ == "__main__":
    check_full_width()
    check_natural_width()
