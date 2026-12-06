from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations
from math import isqrt, prod
from random import Random

from check_stable_thin_wing_square_cuts import exact_intervals


def square_free_sample(n, rng, initial=(), excluded=()):
    result = set(initial)
    blocked = result | set(excluded)
    squares = [q * q for q in range(1, isqrt(n - 1) + 1)]
    for x in result:
        blocked.update(x + sign * d for d in squares for sign in (-1, 1))
    candidates = list(range(n))
    rng.shuffle(candidates)
    for x in candidates:
        if x not in blocked:
            result.add(x)
            blocked.update(x + sign * d for d in squares for sign in (-1, 1))
    assert all(isqrt(y - x) ** 2 != y - x for x in result for y in result if x < y)
    return result


def moment_and_energy(host, n, axes, capacities):
    p, q, r = axes
    roots = (p * q, q * r, r * p)
    caps = [capacities[(n + root * root - 1) // (root * root)] for root in roots]
    d1, d2, d3 = [root * root for root in roots]
    marginals = [Counter(x % d for x in host) for d in (d1, d2, d3)]
    cells = Counter((x % (p * p), x % (q * q), x % (r * r)) for x in host)
    pair_xy, pair_yz, pair_zx = Counter(), Counter(), Counter()
    for (i, j, k), count in cells.items():
        pair_xy[i, j] += count
        pair_yz[j, k] += count
        pair_zx[k, i] += count

    numerator = sum(count * pair_xy[i, j] * pair_yz[j, k] * pair_zx[k, i]
                    for (i, j, k), count in cells.items())
    assert numerator == sum(prod(a[x % d] for a, d in zip(marginals, (d1, d2, d3))) for x in host)
    assert all(max(a.values()) <= cap for a, cap in zip(marginals, caps))
    collision = sum(count ** 2 for count in cells.values())
    seconds = [sum(count ** 2 for count in a.values()) for a in marginals]
    fourths = [sum(count ** 4 for count in a.values()) for a in marginals]
    assert numerator ** 4 <= collision ** 2 * prod(fourths)
    assert numerator ** 4 <= collision ** 2 * prod(cap ** 2 * e for cap, e in zip(caps, seconds))

    rows = defaultdict(list)
    for x in host:
        rows[x % d1].append(x // d1)
    variance = 0
    for row in rows.values():
        residues = Counter(z % (r * r) for z in row)
        row_collision = sum(count ** 2 for count in residues.values())
        assert row_collision >= len(row)
        variance += r * r * row_collision - len(row) ** 2
    assert variance >= 0
    assert variance == r * r * collision - seconds[0]
    return Fraction(numerator, len(host) * prod(caps)), variance


def main():
    capacities, _ = exact_intervals(55)
    rng = Random(20261130)
    axes = (2, 3, 5, 7, 11)
    tests = strict_variance = edits = 0
    for n in (41, 127, 312, 540, 890, 1220, 1700, 1950):
        for _ in range(8):
            host = square_free_sample(n, rng)
            removed = set(rng.sample(sorted(host), max(1, len(host) // 6)))
            edited = square_free_sample(n, rng, host - removed, removed)
            distance = len(edited ^ host)
            edits += bool(edited - host) and bool(host - edited)
            for triple in combinations(axes, 3):
                phi, variance = moment_and_energy(host, n, triple, capacities)
                other_phi, other_variance = moment_and_energy(edited, n, triple, capacities)
                assert abs(other_phi - phi) <= Fraction(5 * distance, max(len(edited), len(host)))
                tests += 2
                strict_variance += (variance > 0) + (other_variance > 0)
    print(f"{tests} actual integer moment and variance checks, {strict_variance} nonzero variances")
    print(f"{tests // 2} edit-stability comparisons, {edits} nonnested host pairs")


if __name__ == "__main__":
    main()
