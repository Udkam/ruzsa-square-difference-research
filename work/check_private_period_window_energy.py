"""Finite checks for projected private-period kernels and actual window counts."""

import cmath
import itertools
import math


def valuation(value, prime, limit):
    depth = 0
    while depth < limit and value % prime == 0:
        value //= prime
        depth += 1
    return depth, value


def square_residues(modulus):
    return {root * root % modulus for root in range(modulus)}


def local_probability(prime, depth, difference):
    """The projected increment law at exponent depth, for s = 1/2."""
    if depth == 0:
        return 1.0
    ratio = math.sqrt(prime)
    coefficient = 2 / (1 + ratio)
    level, unit = valuation(difference, prime, depth)
    if level == depth:
        return ratio ** -((depth + 1) // 2)
    if level % 2 != 0 or pow(unit % prime, (prime - 1) // 2, prime) != 1:
        return 0.0
    shell = level // 2
    return coefficient / (ratio ** (shell + 1) * prime ** (depth - level - 1))


def local_spectra_and_projections():
    projections = spectra = 0
    for prime in (3, 5, 7, 11, 13):
        depth = 4 if prime < 7 else 2
        modulus = prime**depth
        values = [local_probability(prime, depth, a) for a in range(modulus)]
        assert abs(sum(values) - 1) < 1e-11
        assert {a for a, value in enumerate(values) if value > 0} == square_residues(modulus)
        shells = [(a, value) for a, value in enumerate(values) if value > 0]
        for frequency in range(modulus):
            eigenvalue = sum(
                value * cmath.exp(2j * math.pi * ((frequency * a) % modulus) / modulus)
                for a, value in shells
            )
            assert eigenvalue.real >= -1e-10
            if prime % 4 == 1:
                assert abs(eigenvalue.imag) < 1e-10
            else:
                assert abs(eigenvalue.imag) <= eigenvalue.real + 1e-10
            spectra += 1
        for exponent in range(depth + 1):
            smaller = prime**exponent
            marginal = [0.0] * smaller
            for a, value in enumerate(values):
                marginal[a % smaller] += value
            for a, value in enumerate(marginal):
                assert abs(value - local_probability(prime, exponent, a)) < 1e-11
                projections += 1
    return projections, spectra


def factor_prime_powers(modulus):
    factors = {}
    for prime in (3, 5, 7, 11, 13, 17):
        depth, modulus = valuation(modulus, prime, modulus.bit_length())
        if depth:
            factors[prime] = depth
    assert modulus == 1
    return factors


def circle_pair(modulus, difference):
    return modulus * math.prod(
        local_probability(prime, depth, difference)
        for prime, depth in factor_prime_powers(modulus).items()
    )


def max_independent_size(length):
    conflicted = []
    for index in range(length):
        mask = 0
        for other in range(length):
            distance = abs(index - other)
            if distance and math.isqrt(distance) ** 2 == distance:
                mask |= 1 << other
        conflicted.append(mask)

    def search(vertices):
        if not vertices:
            return 0
        first = (vertices & -vertices).bit_length() - 1
        remaining = vertices ^ (1 << first)
        return max(search(remaining), 1 + search(remaining & ~conflicted[first]))

    return search((1 << length) - 1)


def window_energy_check():
    offsets = (0, 2, 5, 8, 10, 13, 15)
    assert len(offsets) == max_independent_size(16)
    assert all(math.isqrt(y - x) ** 2 != y - x for x, y in itertools.combinations(offsets, 2))
    choices = (3 * 7 * 5**2, 3 * 11 * 5, 7 * 11 * 5, 3**2 * 13, 7 * 13)
    windows = tuple(29 * row + row**2 for row in range(18))
    points = [
        (row, offset, start + offset, choices[(row + 3 * index) % len(choices)])
        for row, start in enumerate(windows)
        for index, offset in enumerate(offsets)
    ]
    weights = {modulus: 1 / circle_pair(modulus, 0) for modulus in choices}
    residue_tables = {
        d: square_residues(d)
        for d in {math.gcd(x, y) for x in choices for y in choices}
    }
    total = sum(weights[modulus] for _, _, _, modulus in points)
    inner = total
    repeated_labels = misses = 0
    repeated_energy = cross_energy = 0.0
    for a, b in itertools.combinations(points, 2):
        r1, x1, z1, m1 = a
        r2, x2, z2, m2 = b
        modulus = math.gcd(m1, m2)
        increment = z2 - z1
        direct = circle_pair(modulus, increment)
        reverse = circle_pair(modulus, -increment)
        residues = residue_tables[modulus]
        miss = increment % modulus in residues or -increment % modulus in residues
        assert (direct > 0 or reverse > 0) == miss
        energy = weights[m1] * weights[m2] * (direct + reverse)
        assert energy <= 2 * math.sqrt(weights[m1] * weights[m2]) + 1e-12
        if r1 == r2:
            inner += energy
        elif x1 == x2:
            repeated_labels += 1
            repeated_energy += energy
        else:
            misses += miss
            cross_energy += energy
    assert inner + repeated_energy + cross_energy >= total**2 - 1e-10
    assert cross_energy <= 2 * max(weights.values()) * misses + 1e-12
    assert repeated_labels == len(offsets) * math.comb(len(windows), 2)
    return len(points), misses


def main():
    projections, spectra = local_spectra_and_projections()
    points, misses = window_energy_check()
    print(f"projected probabilities: {projections}; Fourier modes: {spectra}")
    print(f"true window points: {points}; cross-window unequal-label misses: {misses}")


if __name__ == "__main__":
    main()
