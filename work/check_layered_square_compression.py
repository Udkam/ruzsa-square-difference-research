"""Compare weighted square-gap compression with exhaustive unit motions."""

from itertools import combinations, product
from math import isqrt

from check_equal_residue_translate_families import is_square_distance, largest_independent_set, point_set


def square_free(points):
    return all(x < y and not is_square_distance(x, y) for x, y in combinations(points, 2))


def constraint_edges(points):
    for i, j in combinations(range(len(points)), 2):
        r = isqrt(points[j] - points[i])
        yield i, j, r * r + 1
        yield j, i, 1 - (r + 1) ** 2


def least_square_gap_profile(points):
    edges = list(constraint_edges(points))
    height = [0] * len(points)
    for _ in range(max(0, len(points) - 1)):
        updated = height.copy()
        for i, j, weight in edges:
            updated[j] = max(updated[j], height[i] + weight)
        height = updated
    assert all(height[i] + weight <= height[j] for i, j, weight in edges)
    assert all(z <= x for z, x in zip(height, points))
    return tuple(height)


def realized_widths(points, width):
    current = {points}
    possible = {width}
    for k in range(width - 1, 0, -1):
        following = set()
        for profile in current:
            for choices in product((0, 1), repeat=len(profile)):
                moved = tuple(x - c for x, c in zip(profile, choices))
                if all(0 <= x < k for x in moved) and square_free(moved):
                    following.add(moved)
        current = following
        if not current:
            break
        possible.add(k)
    return possible


def sliding(points, width):
    return max((sum(start <= y < start + width for y in points) for start in points), default=0)


def retained_by_layers(points, width):
    for k in range(len(points), -1, -1):
        for subset in combinations(points, k):
            if max(least_square_gap_profile(subset), default=0) < width:
                return k
    raise AssertionError("The empty set always fits")


def main():
    motion_checks = 0
    comparison_checks = 0
    for n in range(2, 12):
        for mask in range(1 << n):
            points = tuple(i for i in range(n) if mask & (1 << i))
            if not square_free(points):
                continue
            canonical = least_square_gap_profile(points)
            assert square_free(canonical)
            possible = realized_widths(points, n)
            for length in range(1, n + 1):
                assert (length in possible) == (max(canonical, default=0) < length)
                motion_checks += 1
                upper_width = max(length, (isqrt(max(0, length - 2)) + 1) ** 2)
                keep = retained_by_layers(points, length)
                assert sliding(points, length) <= keep <= sliding(points, upper_width)
                if isqrt(length) ** 2 == length or isqrt(length - 1) ** 2 == length - 1:
                    assert keep == sliding(points, length)
                comparison_checks += 1

    for q in (12, 17, 25, 39):
        k = q // 5
        length = (q - 1) ** 2 + q
        local = point_set(largest_independent_set(k)((1 << k) - 1))
        old = tuple(sorted(local | {x + length + k for x in local}))
        compressed = tuple(sorted(local | {x + length - k for x in local}))
        assert square_free(old) and square_free(compressed)
        assert max(least_square_gap_profile(old)) < length
        assert sliding(old, length) == len(local)
        assert retained_by_layers(old, length) == 2 * len(local)

    print(f"{motion_checks} exact unit-motion checks, {comparison_checks} sliding bounds, 4 sharp examples")


if __name__ == "__main__":
    main()
