"""Finite checks for the reduced-frequency estimates and actual root phases."""

from cmath import exp
from collections import Counter
from fractions import Fraction
from itertools import product
from math import isqrt, log, pi, sqrt, tau

from check_endpoint_concatenation_by_square_root_phase import arc_filter, root_offsets
from check_stable_thin_wing_square_cuts import exact_intervals


def coefficient(points, frequency):
    return sum(exp(tau * 1j * float(frequency * x)) for x in points) / len(points)


def check_short_arcs(points, width, lower, arc_width):
    order = lower // (4 * arc_width)
    grouped_frequencies = {}
    checked = 0
    for modulus in range(lower, 2 * lower):
        counts = Counter(x % modulus for x in points)
        max_mass = max(
            sum(counts[(start + offset) % modulus] for offset in range(arc_width + 1))
            for start in range(modulus)
        ) / len(points)
        majorant = 1.0
        for a in range(1, order):
            frequency = Fraction(a, modulus)
            assert frequency.denominator >= lower // order
            band = 1 << (frequency.denominator.bit_length() - 1)
            grouped_frequencies.setdefault(band, Counter())[frequency] += 1
            majorant += 2 * (1 - a / order) * abs(coefficient(points, frequency))
        assert 4 * order * max_mass / (pi * pi) <= majorant + 1e-10
        checked += 1

    for band, multiplicities in grouped_frequencies.items():
        frequencies = sorted(multiplicities)
        gaps = [b - a for a, b in zip(frequencies, frequencies[1:])]
        gaps.append(1 + frequencies[0] - frequencies[-1])
        assert min(gaps) >= Fraction(1, 4 * band * band)
        assert all(
            count <= (2 * lower - 1) // t.denominator
            for t, count in multiplicities.items()
        )
        energy = sum(abs(coefficient(points, t)) ** 2 for t in frequencies)
        assert energy <= (4 * band * band + 4 * pi * width) / len(points) + 1e-10
    return checked, sum(map(len, grouped_frequencies.values()))


def check_true_roots(left, right, width):
    edges = layouts = 0
    for root, adjustment in product(range(24, 49), (0, 1, 11)):
        distance = root * root + adjustment
        assert isqrt(distance) == root
        shifted = [distance + y for y in right]
        offsets = root_offsets(distance, width, root)
        margin = max(k * k for k in offsets)
        assert margin < root / 4
        for x, y in product(left, shifted):
            gap = y - x
            actual_root = isqrt(gap)
            if actual_root * actual_root == gap:
                assert actual_root - root in offsets
                assert gap % root == (actual_root - root) ** 2 % root
                edges += 1
        left_mask, right_mask = arc_filter(left, shifted, root, margin, modulus=root)
        assert all(isqrt(y - x) ** 2 != y - x for x, y in product(left_mask, right_mask))
        layouts += 1
    return edges, layouts


def check_prime_completion():
    checks = 0
    for prime in (31, 53, 101, 149):
        for length in (isqrt(prime) + 1, prime // 3, prime // 2):
            interval = range(1, length + 1)
            coefficient_sum = sum(
                abs(sum(exp(-tau * 1j * b * k / prime) for k in interval))
                for b in range(prime)
            )
            assert coefficient_sum <= prime * (2 + log(prime))
            for a in range(1, prime):
                for b in (0, 1, 2, prime - 1):
                    complete = sum(exp(tau * 1j * ((a * x * x + b * x) % prime) / prime)
                                   for x in range(prime))
                    assert abs(abs(complete) - sqrt(prime)) < 1e-9
                incomplete = sum(exp(tau * 1j * ((a * x * x) % prime) / prime) for x in interval)
                assert abs(incomplete) <= coefficient_sum / sqrt(prime) + 1e-9
                checks += 1
    return checks


def main():
    _, hosts = exact_intervals(73)
    profiles = [(width, hosts[width]) for width in (16, 27, 38, 49, 60, 73)]
    profiles.extend([(128, range(128)), (128, range(0, 128, 7)), (128, [0, 47, 127])])
    arcs = frequencies = 0
    for (width, profile), (scale, arc_width) in product(profiles, ((16, 1), (32, 2), (48, 3), (64, 1))):
        new_arcs, new_frequencies = check_short_arcs(profile, width, scale, arc_width)
        arcs += new_arcs
        frequencies += new_frequencies
    edges, layouts = check_true_roots(hosts[73], {72 - x for x in hosts[73]}, 73)
    completions = check_prime_completion()
    print(f"{arcs} arc bounds, {frequencies} reduced-frequency entries")
    print(f"{layouts} real two-window layouts, {edges} original square edges, {completions} prime completions")


if __name__ == "__main__":
    main()
