"""Exact residue caps and truncated divisor weights for the mixture."""

from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import comb, gcd, isqrt, prod

from check_stable_thin_wing_square_cuts import exact_intervals


def squarefree_part(value):
    remainder, part = value, 1
    prime = 2
    while prime * prime <= remainder:
        parity = 0
        while remainder % prime == 0:
            remainder //= prime
            parity ^= 1
        if parity:
            part *= prime
        prime += 1
    return part * remainder


def check_sampling(primes, size):
    samples = [set(group) for group in combinations(primes, size)]
    checks = 0
    for count in range(len(primes) + 1):
        for group in combinations(primes, count):
            observed = Fraction(sum(set(group) <= sample for sample in samples), len(samples))
            expected = Fraction(comb(len(primes) - count, size - count), len(samples)) if count <= size else 0
            assert observed == expected <= Fraction(size, len(primes)) ** count
            weights = {q: Fraction(q + 1, 3) for q in group}
            actual_product = Fraction(
                sum(prod(weights[q] for q in group if q in sample) for sample in samples),
                len(samples),
            )
            independent_product = prod(1 + Fraction(size, len(primes)) * (weights[q] - 1) for q in group)
            assert actual_product <= independent_product
            checks += 1
    return checks


def check_components(primes, choices, width, band, filter_moduli):
    capacities, hosts = exact_intervals(64)
    caps_checked = windows_checked = energies_checked = 0
    for chosen in choices:
        period = prod(chosen)
        base_width = width // (period * period)
        points = {period * (u + period * a) for a in hosts[base_width] for u in range(period)}
        size = len(points)
        assert size == period * capacities[base_width]
        assert min(points) >= 0 and max(points) < width
        for r in range(1, isqrt(width - 1) + 1):
            if r * r % period == 0:
                assert r % period == 0
                assert all(x + r * r not in points for x in points)
        ordered = sorted(points)
        for span in (period - 1, period ** 2 - 1, period ** 2, 2 * period ** 2 + 1, width):
            cap = period * capacities[(span + period ** 2 - 1) // (period ** 2)]
            right = 0
            for left, x in enumerate(ordered):
                while right < size and ordered[right] < x + span:
                    right += 1
                assert right - left <= cap
            windows_checked += 1

        moduli = set(range(1, 151)) | {q ** k for q in primes for k in (2, 3)} | {period ** 2}
        for d in moduli:
            d1 = d // gcd(d, period)
            d2 = d // gcd(d, period * period)
            divisor = gcd(d1, period)
            assert d1 // divisor == d2
            sf = squarefree_part(d2)
            quotient_width = (base_width + d2 * sf - 1) // (d2 * sf)
            cap = (period // divisor) * sf * capacities[quotient_width]
            counts = Counter(x % d for x in points)
            assert max(counts.values()) <= cap
            assert sum(c * c for c in counts.values()) <= cap * size
            # For gamma=3/4, the fourth power of W(d) is sf(d)/d^3.
            quotient_factor = Fraction(sf, divisor ** 4 * d2 ** 3)
            target = Fraction(squarefree_part(d) * gcd(d, period) ** 2, d ** 3)
            assert quotient_factor == target
            caps_checked += 1

        collision_counts = {
            e: sum(c * c for c in Counter(x % e for x in points).values()) for e in band
        }
        for modulus in filter_moduli:
            allowed = [e for e in collision_counts if gcd(e, modulus) == 1]
            direct = Fraction(sum(collision_counts[e] - size for e in allowed), size * size)
            spectral = Fraction(0)
            phi_sum = Fraction(0)
            survivors = [q for q in chosen if modulus % q]
            for count in range(len(survivors) + 1):
                for group in combinations(survivors, count):
                    d = prod(group)
                    phi = prod(q - 1 for q in group)
                    phi_sum += Fraction(phi, d)
                    spectral += phi * sum(Fraction(1, e) for e in allowed if e % d == 0)
            assert direct + Fraction(len(allowed), size) >= spectral
            assert phi_sum == prod(Fraction(2 * q - 1, q) for q in survivors)
            energies_checked += 1
    return caps_checked, windows_checked, energies_checked


if __name__ == "__main__":
    primes = (13, 17, 19, 23, 29)
    groups = list(combinations(primes, 2))
    width = 4 * max(map(prod, groups)) ** 2
    radius = isqrt(width)
    samples = sum(check_sampling(primes, size) for size in range(len(primes) + 1))
    caps, windows, energies = check_components(
        primes, groups, width, range(radius, 2 * radius + 1), (1, 13, 17 * 23, 5 * 11)
    )
    print(f"{len(groups)} true squarefree multiple lifts from exact interval seeds")
    print(f"{caps} residue capacity and prime-factor identities; {samples} sampling bounds")
    print(f"{windows} short-window capacity checks on nonsquare substrates")
    print(f"{energies} exact truncated pair-energy versus saturated Fourier sector checks")
