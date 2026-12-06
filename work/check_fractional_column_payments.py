"""Exact integer checks for fractional-column-payments.md."""

from fractions import Fraction
from itertools import combinations
from math import isqrt


def legal(points):
    return all(isqrt(y - x) ** 2 != y - x for x, y in combinations(sorted(points), 2))


def extremizer(width):
    for size in range(width, -1, -1):
        for points in combinations(range(width), size):
            if legal(points):
                return points
    raise AssertionError


def check_ranges(width, length, prime):
    n = width * prime ** 2
    base = extremizer(width)
    points = {prime ** 2 * x + prime * j for x in base for j in range(length)}
    assert len(points) == len(base) * length and legal(points)
    configurations = 0
    sharp = Fraction()
    for w in range(1, length + 1):
        global_counts = [sum(x % w == r for x in points) for r in range(w)]
        if length % w == 0:
            assert max(global_counts) == min(global_counts)
        assert max(global_counts) * w * length <= (w + length) * len(points)
        for a in range(n):
            counts = [0] * w
            occupancy = 0
            for b in range(a, n):
                if b in points:
                    counts[b % w] += 1
                    occupancy += 1
                # The largest and smallest count test every residue at once.
                dev = max(w * max(counts) - occupancy, occupancy - w * min(counts))
                assert length * dev <= w * occupancy + 2 * w * length
                if length % w == 0:
                    assert dev <= 2 * w
                if dev and dev * sharp.denominator > sharp.numerator * w:
                    sharp = Fraction(dev, w)
                configurations += 1
    return (n, len(points), configurations, sharp)


def check_nested(width, length, prime):
    n = width * prime ** 2
    base = extremizer(width)
    points = {prime ** 2 * x + prime * j for x in base for j in range(length)}
    cases = 0
    for step in range(1, length + 1):
        for w in range(1, length + 1):
            for first in range(n):
                counts = [0] * w
                occupancy = 0
                for j, x in enumerate(range(first, n, step)):
                    if x in points:
                        counts[j % w] += 1
                        occupancy += 1
                    dev = max(w * max(counts) - occupancy, occupancy - w * min(counts))
                    assert length * dev <= 2 * step * w * occupancy + 2 * w * length
                    cases += 1
    return cases


if __name__ == "__main__":
    for parameters in [(7, 4, 5), (6, 5, 7)]:
        n, size, cases, sharp = check_ranges(*parameters)
        print(f"N={n}, |A|={size}, {cases} interval/modulus cases, max discrepancy {sharp}")
        print(f"Nested arithmetic windows verified in {check_nested(*parameters)} cases.")

