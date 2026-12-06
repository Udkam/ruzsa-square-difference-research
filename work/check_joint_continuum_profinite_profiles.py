"""Check the integer CRT channels used for joint profile realization."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import gcd, isqrt

from check_stable_thin_wing_square_cuts import exact_intervals


def square_free_kernel(modulus):
    for root in range(isqrt(modulus), 0, -1):
        if modulus % (root * root) == 0:
            return modulus // (root * root)
    raise AssertionError("every integer is divisible by 1")


def protected_labels(p, count):
    labels = [0]
    base = 1
    while len(labels) < count:
        labels = [digit * p * base + label for digit in range(p) for label in labels]
        base *= p * p
    return base, labels[:count]


def channel_points(n, modulus, q, label, width, host, x, c):
    sf = square_free_kernel(modulus)
    period = modulus * sf * q
    start = min(int(n * x), n - period * width)
    base_residue = c + modulus * ((label - c) * pow(modulus, -1, q) % q)
    points = set()
    for slot in range(sf):
        residue = base_residue + slot * modulus * q
        first = start + (residue - start) % period
        points.update(first + period * z for z in host)
    return points


def check_channels(capacities, hosts):
    configurations = 0
    pair_checks = 0
    for modulus, count, width in product((1, 2, 3, 4, 6, 9, 10, 12, 45),
                                         range(1, 8), (2, 5, 12)):
        p = next(p for p in (2, 3, 5, 7) if gcd(p, modulus) == 1)
        q, labels = protected_labels(p, count)
        sf = square_free_kernel(modulus)
        period = modulus * sf * q
        assert isqrt(period) ** 2 == period
        n = 2 * count * period * width
        targets = [(Fraction((i * i) % count, count), (2 * i + count) % modulus)
                   for i in range(count)]
        targets[-1] = (Fraction(1), targets[-1][1])
        all_points = set()
        for (x, c), label in zip(targets, labels):
            points = channel_points(n, modulus, q, label, width, hosts[width], x, c)
            assert len(points) == sf * capacities[width]
            assert all(0 <= a < n and a % modulus == c for a in points)
            assert all(abs(Fraction(a, n) - x) <= Fraction(1, 2 * count) + Fraction(1, n)
                       for a in points)
            assert not points & all_points
            all_points.update(points)
        for a, b in combinations(sorted(all_points), 2):
            assert isqrt(b - a) ** 2 != b - a
            pair_checks += 1
        assert len(all_points) == count * sf * capacities[width]
        # Compare against the valid exact-capacity upper bound from
        # partitioning I_N into intervals of size at most width.
        upper_cap = ((n + width - 1) // width) * capacities[width]
        assert 5 * modulus * q * len(all_points) >= upper_cap
        configurations += 1
    return configurations, pair_checks


def check_histograms(capacities, hosts):
    tests = 0
    width = 3
    for modulus, bins in product(range(1, 8), range(1, 9)):
        p = next(p for p in (2, 3, 5, 7) if gcd(p, modulus) == 1)
        for histogram in (
            {(j, c): 2 for j in range(bins) for c in range(modulus)},
            {(j, c): (3 + (j + 2 * c) % 3) for j in range(bins) for c in range(modulus)},
        ):
            targets = [(Fraction(2 * j + 1, 2 * bins), c)
                       for (j, c), multiplicity in histogram.items()
                       for _ in range(multiplicity)]
            q, labels = protected_labels(p, len(targets))
            sf = square_free_kernel(modulus)
            n = 2 * len(targets) * modulus * sf * q * width
            actual = Counter()
            for (x, c), label in zip(targets, labels):
                points = channel_points(n, modulus, q, label, width, hosts[width], x, c)
                actual.update((a * bins // n, a % modulus) for a in points)
            assert actual == {cell: amount * sf * capacities[width]
                              for cell, amount in histogram.items()}
            tests += 1
    return tests


def check_local_bounds(capacities, hosts):
    checks = 0
    for n, d in product(range(4, len(capacities)), range(1, 16)):
        sf = square_free_kernel(d)
        for lo in range(0, n, 4):
            for hi in range(lo + 1, n + 1, 5):
                width_bound = min(n, (hi - lo + d * sf - 1) // (d * sf) + 2)
                for residue in range(d):
                    actual = sum(lo <= a < hi and a % d == residue for a in hosts[n])
                    assert actual <= sf * capacities[width_bound]
                    checks += 1
    return checks


if __name__ == "__main__":
    capacities, hosts = exact_intervals(45)
    configurations, pairs = check_channels(capacities, hosts)
    print(f"{configurations} finite joint profiles; {pairs} actual square-difference checks")
    print(f"{check_histograms(capacities, hosts)} exact rational histograms")
    print(f"{check_local_bounds(capacities, hosts)} exact local capacity envelopes")
