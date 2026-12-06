"""Two exact enumerators of the end-window graph, and half-open interval checks."""

from collections import Counter
from fractions import Fraction
from math import floor, gcd, isqrt


def square(d):
    return d >= 0 and isqrt(d) ** 2 == d


def by_points(m, n, d, v, w):
    return {
        (x, v - z) for x in range(w + 1) for z in range(w + 1)
        if (gap := d + n * (v - z) - m * x) > 0 and square(gap)
        and not square(v - z - x)
    }


def by_roots(m, n, d, v, w):
    high = d + n * v
    common = gcd(m, n)
    step = m // common
    found = set()
    first_root = max(1, isqrt(max(0, high - (m + n) * w)))
    for r in range(first_root, isqrt(high) + 1):
        remainder = high - r**2
        if remainder % common:
            continue
        start = remainder // common * pow(n // common, -1, step) % step
        for z in range(start, w + 1, step):
            x = (remainder - n * z) // m
            if 0 <= x <= w and not square(v - z - x):
                assert (x, v - z) not in found
                found.add((x, v - z))
    return found


def check_end_windows():
    checks = edges = 0
    for v, w in ((1727, 18), (10000, 63)):
        for p in range(1, 7):
            for q in range(1, 7):
                m, n = p**2, q**2
                common = gcd(m, n)
                for center in (40 * w * (m + n), v * max(m, n), 2 * v * (m + n)):
                    for r0 in (0, 1, 2):
                        d = center - n * v
                        d += (r0**2 - d) % common
                        if (m, d) == (n, 0):
                            continue
                        expected = by_points(m, n, d, v, w)
                        assert expected == by_roots(m, n, d, v, w)
                        edges += len(expected)
                        checks += 1
    return checks, edges


def check_root_classes():
    for q in range(1, 101):
        m = q**2
        counts = Counter(r * r % m for r in range(m))
        assert max(counts.values()) == q


def check_real_boxes():
    # Non-coprime square moduli. 2-0 is not a square mod 9,
    # whereas 0-2 is one: only one physical order is allowed.
    rows = [(9, 0, Fraction(0)), (36, 2, Fraction(25, 2))]
    budget = Fraction(97, 2)
    terms = 0
    for width in range(1, 80):
        stamps = []
        for m, residue, left in rows:
            start = residue + m * ((width * left - residue) // m + 1)
            points = {start + m * a for a in range(width)}
            assert width * left < min(points) <= max(points) <= width * (left + m)
            assert max(points) - 1 < floor(width * budget)
            stamps.append(points)
        for x in stamps[0]:
            for y in stamps[1]:
                assert x < y and not square(y - x)
                terms += 1
    return terms


if __name__ == "__main__":
    check_root_classes()
    print("End-window configurations and edges:", check_end_windows())
    print("Cross-row positive differences checked:", check_real_boxes())
    print("Maximum square-root multiplicities verified through q=100.")
