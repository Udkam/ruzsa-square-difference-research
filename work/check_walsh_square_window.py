"""Recompute the n=35 square-window example with the Python standard library."""

from collections import Counter
from functools import cache
from math import isqrt


def is_square(value):
    return value > 0 and isqrt(value) ** 2 == value


def independence_number(points, adjacent):
    neighbors = [
        sum(1 << j for j, y in enumerate(points) if adjacent(x, y))
        for x in points
    ]

    @cache
    def solve(mask):
        if not mask:
            return 0
        live = [j for j in range(len(points)) if mask & (1 << j)]
        j = max(live, key=lambda i: (neighbors[i] & mask).bit_count())
        if not neighbors[j] & mask:
            return len(live)
        omit = mask & ~(1 << j)
        return max(solve(omit), 1 + solve(omit & ~neighbors[j]))

    return solve((1 << len(points)) - 1)


def main():
    n, shift = 35, 36
    peak = frozenset([0, 6, 12, 14, 17, 19, 24, 27, 29, 32, 34])
    labels = (0, 12, 14, 17, 19, 24, 29)
    assert peak <= set(range(n)) and set(labels) <= peak
    assert not any(is_square(abs(x-y)) for x in peak for y in peak)
    assert len(peak) == independence_number(range(n), lambda x, y: is_square(abs(x-y)))

    def cross(left, right):
        return sum(is_square(shift+y-x) for x in left for y in right)

    assert all(is_square(shift+y-x) == (x == y) for x in labels for y in labels)
    assert len(labels) == independence_number(
        sorted(peak), lambda x, y: x != y and (is_square(shift+y-x) or is_square(shift+x-y))
    )

    def verify_family(left_holes, right_holes):
        size = len(left_holes)
        sign_rows = []
        for u, x in enumerate(left_holes):
            positive = 0
            for v, y in enumerate(right_holes):
                actual = cross(peak-x, peak-y)
                intersection = (u & v).bit_count()
                assert len(x & y) == intersection
                assert actual == cross(peak, peak) - cross(x, peak) - cross(peak, y) + intersection
                positive |= (actual % 2 == 0) << v
            sign_rows.append(positive)
        for i, row in enumerate(sign_rows):
            for j, other in enumerate(sign_rows):
                dot = size - 2 * (row ^ other).bit_count()
                assert dot == (size if i == j else 0)
        return size

    holes = [frozenset(x for i, x in enumerate(labels) if u & (1 << i))
             for u in range(1 << len(labels))]
    size = verify_family(holes, holes)
    triples = [(0, 12, 14), (17, 19, 29)]
    left = [frozenset(b if u & (1 << i) else a for i, (a, b, c) in enumerate(triples))
            for u in range(1 << len(triples))]
    right = [frozenset(b if v & (1 << i) else c for i, (a, b, c) in enumerate(triples))
             for v in range(1 << len(triples))]
    for holes_at_one_side in left + right:
        assert Counter(x % 2 for x in holes_at_one_side) == {0: 1, 1: 1}
    fixed_size = verify_family(left, right)
    remaining = peak - set(labels)
    assert cross(peak, peak) == 20 and cross(remaining, remaining) == 5
    print(f"D({n})={len(peak)}, shift={shift}, induced_matching={len(labels)}")
    print(f"Gram entries checked: {size**2} unrestricted, {fixed_size**2} fixed mod 2")
    print(f"Cross edges: {cross(peak, peak)} in the full peak, {cross(remaining, remaining)} after all holes")


if __name__ == "__main__":
    main()
