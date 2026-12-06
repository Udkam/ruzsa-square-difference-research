"""Exact universal disjoint-copy shifts and an independent small-seed check."""

from itertools import combinations
from math import isqrt


def square(x):
    return isqrt(x) ** 2 == x


def maximal_width(shift):
    # At width > shift either the singleton conflicts or {0,shift} overlaps.
    if square(shift):
        return 0
    m = isqrt(shift)
    below = m
    while below >= 1 and square(shift - below**2):
        below -= 1
    lower_distance = shift - below**2 if below else shift
    above = m + 1
    while square(above**2 - shift):
        above += 1
    return min(shift, lower_distance, above**2 - shift)


def first_shifts(limit):
    first = [0]
    shift = 0
    while len(first) <= limit:
        shift += 1
        width = min(limit, maximal_width(shift))
        first.extend([shift] * max(0, width + 1 - len(first)))
    return first


def predicted_shifts(limit):
    result = [0] * (limit + 1)
    for n in range(1, limit + 1):
        k = isqrt((n + 2) // 8) + 1
        result[n] = 4 * k**4 + 1
    a = 3
    while (a**4 - 2 * a**2 - 3) // 2 <= limit:
        left = (a**4 - 2 * a**2 - 3) // 2
        right = (a**4 - 3) // 2
        m = (a**4 + 2 * a**2 + 5) // 8
        for n in range(left, min(limit, right) + 1):
            result[n] = m**2 - a**2
        a += 2
    return result


def check_small_seeds(first):
    def legal(points):
        return all(not square(abs(y - x)) for x, y in combinations(points, 2))

    count = 0
    for n in range(1, 13):
        seeds = [
            set(seed) for size in range(1, n + 1)
            for seed in combinations(range(n), size) if legal(seed)
        ]
        for h in range(1, first[n] + 1):
            ok = True
            for seed in seeds:
                right = {h + x for x in seed}
                if not seed.isdisjoint(right) or not legal(seed | right):
                    ok = False
                    break
            assert ok == (h == first[n]), (n, h)
            count += 1
    return count


if __name__ == "__main__":
    limit = 4096
    first = first_shifts(limit)
    predicted = predicted_shifts(limit)
    assert maximal_width(5) == 5
    small = check_small_seeds(first)
    failures = [n for n in range(1, limit + 1) if first[n] != predicted[n]]
    assert failures and max(failures) == 88, failures
    print(f"Exhaustive shifts for {limit} widths, small seed/shift tests: {small}")
    print(f"Two-family formula: all widths 89..{limit} agree")
    print("Last mismatches:", failures[-8:])
    print("Selected exact shifts:", [(n, first[n]) for n in (5, 6, 30, 36, 39, 88, 89, 300, 311, 312, 3198, 4096)])
