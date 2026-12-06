"""Finite integer, rational polynomial and Euclidean path checks."""

from fractions import Fraction
from itertools import combinations
from math import ceil, cos, dist, isqrt, log, pi, sin, sqrt

from check_wide_exchange_paths import maximum_independent


def square_edge(x, y):
    return x != y and isqrt(abs(y - x)) ** 2 == abs(y - x)


def path_checks(rows):
    n = len(rows)
    origin = (0,) * len(rows[0])
    radii = [dist(row, origin) for row in rows]
    total = sum(radii)
    variation = sum(dist(x, y) for x, y in zip(rows, rows[1:]))
    total_square_cost = 0
    for step in range(1, n):
        pairs = list(zip(rows, rows[step:]))
        cost = sum(
            (radii[i] + radii[i + step] - dist(x, y)) / 2
            for i, (x, y) in enumerate(pairs)
        )
        identity = total - (
            sum(radii[:step]) + sum(radii[-step:])
            + sum(dist(x, y) for x, y in pairs)
        ) / 2
        assert abs(identity - cost) <= 1e-10 * (1 + total)
        assert cost + 1e-10 * total >= total - step * (total / n + 1.5 * variation)
        if isqrt(step) ** 2 == step:
            total_square_cost += cost
    q = isqrt(int(1 / (2 * (1 / n + 1.5 * variation / total))))
    assert total_square_cost + 1e-10 * total >= q * total / 2
    return total_square_cost / total


def chebyshev(degree, x):
    a, b = Fraction(1), x
    for _ in range(degree):
        a, b = b, 2 * x * b - a
    return a


def endpoint_polynomial(length, width, prefix, chosen):
    stop = max(2 * prefix, ceil(log(2 * length)))
    gates = []
    cutoff = stop
    if 2 * stop > width - 1:
        stop = width
    else:
        while 2 * cutoff <= width - 1:
            degree = ceil(12 * stop * sqrt(width / cutoff))
            gates.append([
                chebyshev(degree, 1 + Fraction(2 * (cutoff - i), width - 1 - cutoff))
                for i in range(width)
            ])
            cutoff *= 2
    values = []
    for i in range(width):
        value = Fraction(0)
        for b in chosen:
            basis = Fraction(1)
            for j in range(stop):
                if j != b:
                    basis *= Fraction(i - j, b - j)
            for gate in gates:
                basis *= gate[i] / gate[b]
            value += basis**2
        assert value == 1 if i in chosen else 0 <= value <= Fraction(1, length**6)
        values.append(value)
    return values


def certified_gain(length, old, values):
    sites = range(len(values))
    old_fee = sum(
        max((values[i] for i in sites if square_edge(a, length + i)), default=0)
        for a in old
    )
    edge_fee = sum(
        min(values[i], values[j])
        for i, j in combinations(sites, 2) if square_edge(i, j)
    )
    return (sum(values) - old_fee - edge_fee) / max(values)


def exact_hosts():
    checked = []
    for length in range(8, 23):
        large = next(maximum_independent(range(length + 1), True))
        if len(large) == maximum_independent(range(length)):
            continue
        assert length in large
        old = set(large) - {length}
        width = isqrt(isqrt(length**3))
        values = endpoint_polynomial(length, width, 1, {0})
        gain = certified_gain(length, old, values)
        assert gain >= 1 - Fraction(len(old) + width * isqrt(width), length**6)
        checked.append((length, width, len(old)))
    assert checked
    return checked


if __name__ == "__main__":
    ratios = []
    for width in (17, 64, 191):
        for degree in (1, 2, 4):
            algebraic = [
                (1, i / width - 0.5, (2 * i / width - 1) ** degree)
                for i in range(width)
            ]
            periodic = [
                (1, cos(2 * pi * degree * i / width), sin(2 * pi * i / width))
                for i in range(width)
            ]
            ratios.extend([path_checks(algebraic), path_checks(periodic)])
    print("Path checks on 18 vector sequences; exterior-fee ratios", min(ratios), max(ratios))
    print("Free endpoint at exact old maxima (L,H,D(L)):", exact_hosts())
    for width, prefix in ((20, 5), (49, 3)):
        values = endpoint_polynomial(64, width, prefix, {0, 2})
        gain = certified_gain(64, (), values)
        assert gain >= 2 - Fraction(width * isqrt(width), 64**6)
    print("Two-site interpolation at widths 20 and 49 (three dyadic cutoffs in the latter).")
