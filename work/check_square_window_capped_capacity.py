"""Exhaustively check the square-window cap operator on a finite interval."""

from collections import defaultdict
from math import isqrt

from check_equal_residue_translate_families import is_square_distance, largest_independent_set


def independent_sets(width):
    right_neighbours = [
        sum(1 << y for y in range(x + 1, width) if is_square_distance(x, y))
        for x in range(width)
    ]

    def extend(points, unused):
        yield points
        while unused:
            bit = unused & -unused
            unused ^= bit
            x = bit.bit_length() - 1
            yield from extend((*points, x), unused & ~right_neighbours[x])

    return extend((), (1 << width) - 1)


def square_windows_fit(points, cap):
    if not points:
        return True
    if cap(1) < 1:
        return False
    # Check minimal windows through the first and last selected point. Longer
    # windows impose no additional condition for the monotone caps used here.
    for q in range(1, isqrt(points[-1] - points[0]) + 1):
        step = q * q
        fibres = defaultdict(list)
        for x in points:
            fibres[x % step].append(x // step)
        for indexes in fibres.values():
            for i, left in enumerate(indexes):
                for j in range(i + 1, len(indexes)):
                    if j - i + 1 > cap(indexes[j] - left + 1):
                        return False
    return True


def main():
    width = 24
    exact = largest_independent_set(width)
    real = [exact((1 << n) - 1).bit_count() for n in range(width + 1)]
    candidates = list(independent_sets(width))
    pullbacks = 0
    for shared_prefix in (4, 7, 10):
        def cap(length):
            return max(real[min(length, shared_prefix)], isqrt(1 + length))

        allowed = [square_windows_fit(points, cap) for points in candidates]
        capacity = [0] * (width + 1)
        for points, eligible in zip(candidates, allowed):
            if eligible and points:
                n = points[-1] + 1
                capacity[n] = max(capacity[n], len(points))
        for n in range(1, width + 1):
            capacity[n] = max(capacity[n], capacity[n - 1])
        assert capacity[:shared_prefix + 1] == real[:shared_prefix + 1]
        assert all(capacity[n] <= cap(n) for n in range(1, width + 1))
        assert all(square_windows_fit(points, capacity.__getitem__) == eligible
                   for points, eligible in zip(candidates, allowed))

        for points, eligible in zip(candidates[::101], allowed[::101]):
            if not eligible:
                continue
            for dilation in (2, 3, 6):
                lifted = tuple(dilation * dilation * x - 17 for x in points)
                assert square_windows_fit(lifted, cap)
                for root in (2, 3, 5):
                    step = root * root
                    fibres = defaultdict(list)
                    for x in lifted:
                        fibres[x % step].append(x // step)
                    assert all(square_windows_fit(indexes, cap) for indexes in fibres.values())
                    pullbacks += len(fibres)
        print(f"prefix {shared_prefix}: F({width}) = {capacity[width]}, D({width}) = {real[width]}")
    print(f"{3 * len(candidates)} family comparisons, {pullbacks} dilated fibre checks")


if __name__ == "__main__":
    main()
