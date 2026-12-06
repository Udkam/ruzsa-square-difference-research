from collections import Counter, defaultdict
from cmath import exp
from fractions import Fraction
from itertools import combinations, product
from math import fsum, isqrt, pi, prod, sin
from random import Random

from check_guarded_cyclic_fibres import crt


ARC = Fraction(1, 200)


def height_mode(m):
    j = round(Fraction(2 * m, 5))
    return j, Fraction(2 * m, 5) - j


def row_energy(row, step, residue, m, height, cut):
    j, theta = height_mode(m)
    width = float(ARC / max(m, height))
    coeff = defaultdict(complex)
    for x in row:
        y = (x - residue) // step
        u, a = divmod(y, m)
        coeff[u] += exp(2j * pi * (j * ((a - cut) % m) / m + float(theta * u)))
    total = fsum(abs(value) ** 2 for value in coeff.values())
    for (u, left), (v, right) in combinations(coeff.items(), 2):
        angle = 2 * pi * width * (u - v)
        total += 2 * (left * right.conjugate()).real * sin(angle) / angle
    return max(total, 0.0)


def tuple_count(points, steps):
    counts = [Counter(x % step for x in points) for step in steps]
    return sum(prod(count[x % step] for count, step in zip(counts, steps)) for x in points)


def check_layout(primes, root, rng):
    moduli = tuple(p * p for p in primes)
    period = prod(moduli)
    steps = tuple(period // m for m in moduli)
    height = root * root
    labels = [tuple(p * a for a in range(p)) for p in primes]
    points = {
        crt(coords, moduli) + period * root * layer
        for coords in product(*labels)
        for layer in range(root)
    }
    checked_pairs = 0
    for x, y in combinations(sorted(rng.sample(sorted(points), 90)), 2):
        assert isqrt(y - x) ** 2 != y - x
        checked_pairs += 1

    arithmetic = edited_rows = certified_rows = 0
    original_tuples = tuple_count(points, steps)
    for m, step in zip(moduli, steps):
        rows = defaultdict(list)
        for x in sorted(points):
            rows[x % step].append(x)
        deleted = set()
        for residue, row in rows.items():
            cut = (-residue * pow(step, -1, m)) % m
            j, theta = height_mode(m)
            test_theta = theta + ARC / max(m, height)
            classes = defaultdict(list)
            for x in row:
                y = (x - residue) // step
                u, a = divmod(y, m)
                classes[y % 5].append(x)
                lifted = (a - cut) % m
                direct = Fraction(j * lifted, m) + test_theta * u
                corrected = (
                    Fraction(-j * cut, m) + Fraction(2 * y, 5)
                    + (test_theta - theta) * u - theta * Fraction(a, m)
                )
                assert (direct - corrected).denominator == 1
                arithmetic += 1

            candidates = max(classes.values(), key=len)
            count = len(row) // 50
            assert count >= 2 and Fraction(count, len(candidates)) <= Fraction(1, 10)
            threshold = (count / 10) ** 2
            if row_energy(row, step, residue, m, height, cut) < threshold:
                removed = set(rng.sample(candidates, count))
                remaining = [x for x in row if x not in removed]
                assert row_energy(removed, step, residue, m, height, cut) > 4 * threshold
                assert row_energy(remaining, step, residue, m, height, cut) >= threshold
                deleted.update(removed)
                edited_rows += 1
            certified_rows += 1

        result = points - deleted
        assert len(result) >= Fraction(49, 50) * len(points)
        assert tuple_count(result, steps) >= Fraction(3, 5) * original_tuples
    return arithmetic, edited_rows, certified_rows, checked_pairs


if __name__ == "__main__":
    rng = Random(20261130)
    totals = [0, 0, 0, 0]
    for primes, root in (((7, 11, 13), 19), ((7, 11, 17), 17), ((7, 13, 17), 19)):
        for i, count in enumerate(check_layout(primes, root, rng)):
            totals[i] += count
    arithmetic, edited, certified, pairs = totals
    print(f"{arithmetic} exact lifted-phase congruences; {certified} actual rows certified")
    print(f"{edited} rows actually thinned; {pairs} sampled physical square-edge checks")
    print("9 direction/layout cases retained size and four-point count")
