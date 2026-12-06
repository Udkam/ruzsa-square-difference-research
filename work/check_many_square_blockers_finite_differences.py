"""Check exact finite differences and integer common-neighbour certificates."""

from itertools import combinations, product
from math import comb, factorial, isqrt


def difference(values, order, start=0):
    return sum((-1) ** (order - i) * comb(order, i) * values[start + i]
               for i in range(order + 1))


def square(value):
    return value > 0 and isqrt(value) ** 2 == value


def exterior_pair_neighbours(a, b):
    delta = b - a
    for left in range(1, isqrt(delta) + 1):
        if delta % left:
            continue
        right = delta // left
        if (right - left) % 2 == 0 and right > left:
            small = (right - left) // 2
            yield a - small * small
            yield b + small * small


def check_exterior_arrays():
    arrays, common = 0, 0
    for m, width in product(range(2, 6), range(1, 6)):
        for d in range(8, 81):
            starts = [j * d for j in range(2 * m)]
            shift = 4 ** m
            starts[-1] += shift * width
            rightmost = starts[-1] + width - 1
            candidates = {
                y
                for a, b in product(range(width), range(d, d + width))
                for y in exterior_pair_neighbours(a, b)
                if y < 0 or y > rightmost
            }
            for y in candidates:
                if not all(
                    any(square(abs(y - x)) for x in range(start, start + width))
                    for start in starts
                ):
                    continue
                common += 1
                distance = -y if y < 0 else y - rightmost
                root_threshold = (4 * factorial(m) * d ** m) ** 2
                width_threshold = (2 ** (m + 1) * (shift + 1) * width) ** 2
                assert distance ** (2 * m - 1) < root_threshold or distance < width_threshold
            arrays += 1
    print(f"Checked {arrays} prescribed arrays and {common} exterior common neighbours")


def check_staggering():
    cases = 0
    for m in range(2, 6):
        order = 2 * m - 1
        shift = 4 ** m
        roots = [10000000 + j for j in range(2 * m)]
        unshifted_points = [r * r - roots[0] ** 2 for r in roots]
        width = order * order + 1
        d = 2 * roots[0]
        y = -(roots[0] ** 2)
        assert all(j * d <= x < j * d + width for j, x in enumerate(unshifted_points))
        assert all(square(x - y) for x in unshifted_points)
        assert all(difference(roots, m, j) == 0 for j in range(m))
        assert difference(unshifted_points, order) == 0
        shifted_last = order * d + shift * width
        assert not any(square(x - y) for x in range(shifted_last, shifted_last + width))
        for offsets in product((0, width - 1), repeat=2 * m):
            points = [j * d + offset for j, offset in enumerate(offsets)]
            points[-1] += shift * width
            assert difference(points, order) > 0
            cases += 1
    print(f"Checked {cases} endpoint-offset patterns and four unshifted far-away witnesses")


def check_two_copies():
    cases = 0
    lobe_pairs = 0
    for m, width in product(range(2, 6), range(1, 5)):
        local_width = width + 2 * width * width
        d = 8 * local_width * local_width
        shift = 4 ** m
        a = [j * d for j in range(2 * m)]
        a[-1] += shift * width
        hull = a[-1] + width
        radius = 4 * factorial(m) * d ** m + (2 ** (m + 1) * (shift + 1) * width) ** 2
        second_start = hull + 2 * radius + d + 1
        b = [x + second_start for x in a]
        candidates = {
            y
            for array in (a, b)
            for x, z in product(range(array[0], array[0] + width),
                                range(array[1], array[1] + width))
            for y in exterior_pair_neighbours(x, z)
            if y < array[0] or y >= array[-1] + width
        }
        for y in candidates:
            assert not all(
                any(square(abs(x - y)) for x in range(start, start + width))
                for start in a + b
            )
        for first, second in combinations(a + b, 2):
            lowest = second - first - (local_width - 1)
            highest = second - first + (local_width - 1)
            assert isqrt(highest) - isqrt(lowest - 1) <= 1
            lobe_pairs += 1
        cases += 1
    print(f"Checked {cases} double arrays and {lobe_pairs} local visible-square bounds")


if __name__ == "__main__":
    check_exterior_arrays()
    check_staggering()
    check_two_copies()
