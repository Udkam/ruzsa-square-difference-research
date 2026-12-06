"""Exact checks for a divisor-band decomposition on actual integer sets."""

from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, product
from math import gcd, isqrt, prod

from check_stable_thin_wing_square_cuts import exact_intervals


@lru_cache(maxsize=None)
def divisors(n):
    return tuple(sorted(d for a in range(1, isqrt(n) + 1) if n % a == 0
                        for d in ({a, n // a})))


def prime(n):
    return n >= 2 and all(n % a for a in range(2, isqrt(n) + 1))


def modulus_energy(points, q):
    counts = Counter(x % q for x in points)
    return q * sum(n * n for n in counts.values())


def primitive_energies(points, bound):
    energies = [0] * (bound + 1)
    for q in range(1, bound + 1):
        energies[q] = modulus_energy(points, q) - sum(
            energies[d] for d in divisors(q) if d < q
        )
        assert energies[q] >= 0
    return energies


def band_identity(points, start, moduli):
    energies = primitive_energies(points, 2 * start)
    weights = Counter()
    pairs = 0
    for e in moduli:
        pairs += sum(count * (count - 1) // 2
                     for count in Counter(x % e for x in points).values())
        for q in divisors(e):
            weights[q] += Fraction(1, e)
    assert sum(weights[q] * energies[q] for q in weights) == (
        2 * pairs + len(points) * len(moduli)
    )
    assert all(weight <= Fraction(2, q) for q, weight in weights.items())
    return weights, energies, pairs


def check_actual_extremizers(hosts):
    checked = 0
    for width, start in product((12, 17, 23, 39, 58, 64), (2, 5, 11, 17, 27)):
        points = hosts[width]
        band = range(start, 2 * start + 1)
        weights, _, _ = band_identity(points, start, band)
        assert all(weights[q] >= Fraction(1, 4 * q)
                   for q in range(1, start // 2 + 1))
        checked += 1
        for modulus_filter in (lambda e: gcd(e, 30) == 1, prime):
            restricted = [e for e in band if modulus_filter(e)]
            weights, _, _ = band_identity(points, start, restricted)
            if all(gcd(e, 30) == 1 for e in restricted):
                assert all(gcd(q, 30) == 1 for q in weights)
            if all(prime(e) for e in restricted):
                assert all(q == 1 or q >= start for q in weights)
            checked += 1
    return checked


def legal(points):
    return all(isqrt(abs(a - b)) ** 2 != abs(a - b)
               for a, b in combinations(points, 2))


def check_scaled_anchors(hosts):
    checked = 0
    for s, width in product((3, 5, 15, 21, 105), (17, 31, 64)):
        points = sorted(s * s * x for x in hosts[width])
        assert legal(points)
        quarter = max(1, len(points) // 4)
        for wing in (points, points[:quarter], points[-quarter:]):
            divisor_weight = 0
            for q in divisors(s * s):
                assert len({x % q for x in wing}) == 1
                phi = sum(gcd(a, q) == 1 for a in range(q))
                divisor_weight += Fraction(phi, q)
            assert divisor_weight == prod(Fraction(3 * p - 2, p)
                                         for p in divisors(s) if prime(p))
            start = 2 * s * s
            assert all(
                sum(Fraction(1, e) for e in range(start, 2 * start + 1) if e % q == 0)
                >= Fraction(1, 4 * q)
                for q in divisors(s * s)
            )
            checked += 1
    return checked


if __name__ == "__main__":
    _, exact_hosts = exact_intervals(64)
    print(f"{check_actual_extremizers(exact_hosts)} exact divisor-band Fourier identities on real maxima")
    print(f"{check_scaled_anchors(exact_hosts)} square dilations and wing divisibility weights")
