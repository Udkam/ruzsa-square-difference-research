"""Finite physical checks for the guarded construction and its support bound."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import isqrt, prod
from random import Random

from check_stable_thin_wing_square_cuts import exact_intervals


def ceil_div(n, d):
    return (n + d - 1) // d


def crt(residues, moduli):
    modulus = prod(moduli)
    value = 0
    for residue, part in zip(residues, moduli):
        factor = modulus // part
        value += residue * factor * pow(factor, -1, part)
    return value % modulus


def cyclic_moment(points, pair_moduli, caps):
    counts = [Counter(x % step for x in points) for step in pair_moduli]
    assert all(max(row.values()) <= cap for row, cap in zip(counts, caps))
    numerator = sum(
        prod(row[x % step] for row, step in zip(counts, pair_moduli))
        for x in points
    )
    return Fraction(numerator, len(points) * prod(caps))


def guarded_layout(n, primes, guard, labels, fibres, allowed):
    moduli = [p * p for p in primes]
    period = prod(moduli)
    center_period = guard * period
    centers = {
        crt((labels[0], *coordinates), (guard, *moduli)) + center_period * z
        for coordinates in product(*allowed)
        for z in fibres[n // center_period]
    }
    points = centers.copy()
    for i in range(3):
        fixed = [j for j in range(3) if j != i]
        pair_moduli = [moduli[j] for j in fixed]
        step = guard * prod(pair_moduli)
        row_count = n // step
        points.update(
            crt((labels[i + 1], *coordinates), (guard, *pair_moduli)) + step * z
            for coordinates in product(*(allowed[j] for j in fixed))
            for z in fibres[row_count]
        )
    return points, centers


def bound_for_supported(points, primes, allowed, pair_moduli, caps, cell_cap):
    good = [set(labels) for labels in allowed]
    assert all(
        sum(x % (p * p) in labels for p, labels in zip(primes, good)) >= 2
        for x in points
    )
    edges = [
        min(1, Fraction(len(labels) * cell_cap, cap))
        for labels, cap in zip(allowed, caps)
    ]
    central_bound = min(edges)
    outer_bound = max(a * b for a, b in combinations(edges, 2))
    assert cyclic_moment(points, pair_moduli, caps) <= (
        central_bound + (1 - central_bound) * outer_bound
    )


def main():
    capacities, fibres = exact_intervals(60)
    random = Random(20261130)
    fixture_count = tested_pairs = support_checks = strict_improvements = 0
    for primes, guard, labels in (
        ((2, 3, 7), 25, (0, 2, 5, 7)),
        ((3, 5, 7), 16, (0, 2, 5, 8)),
    ):
        period = prod(p * p for p in primes)
        pair_moduli = [period // (p * p) for p in primes]
        for width_bump in range(4):
            n = (guard + width_bump) * period
            for kind in (0, 1, 2):
                allowed = [
                    tuple(p * j for j in range(max(1, p - kind)))
                    for p in primes
                ]
                points, centers = guarded_layout(n, primes, guard, labels, fibres, allowed)
                assert min(points) >= 0 and max(points) < n
                for x, y in combinations(sorted(points), 2):
                    assert isqrt(y - x) ** 2 != y - x
                    tested_pairs += 1
                cell_cap = capacities[ceil_div(n, period)]
                cell_seed = capacities[n // (guard * period)]
                row_widths = [n // (guard * step) for step in pair_moduli]
                row_seeds = [capacities[t] for t in row_widths]
                # Certified upper bounds on the corresponding real row capacities.
                caps = [
                    ceil_div(ceil_div(n, step), width) * seed
                    for step, width, seed in zip(pair_moduli, row_widths, row_seeds)
                ]
                cardinalities = list(map(len, allowed))
                assert len(centers) == cell_seed * prod(cardinalities)
                assert len(points) == len(centers) + sum(
                    seed * prod(cardinalities[j] for j in range(3) if j != i)
                    for i, seed in enumerate(row_seeds)
                )
                lower = Fraction(len(centers), len(points)) * prod(
                    Fraction(seed, cap) for seed, cap in zip(row_seeds, caps)
                )
                full_moment = cyclic_moment(points, pair_moduli, caps)
                assert full_moment >= lower
                center_moment = cyclic_moment(centers, pair_moduli, caps)
                strict_improvements += full_moment > center_moment
                bound_for_supported(points, primes, allowed, pair_moduli, caps, cell_cap)
                support_checks += 1
                for _ in range(8):
                    kept = set(random.sample(sorted(points), random.randint(1, len(points))))
                    bound_for_supported(kept, primes, allowed, pair_moduli, caps, cell_cap)
                    support_checks += 1
                fixture_count += 1
    print(f"{fixture_count} guarded layouts and {tested_pairs} actual square-edge checks")
    print(f"{support_checks} support bounds and {strict_improvements} improvements over centers only")


if __name__ == "__main__":
    main()
