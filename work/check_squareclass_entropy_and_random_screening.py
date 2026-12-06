"""Exact same-class wedge and random linear screen checks on real sets."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import isqrt, prod

from check_cut_information_exact_exchanges import check_record
from check_stable_thin_wing_square_cuts import exact_intervals


def factorize(x):
    factors = {}
    for prime in range(2, isqrt(x) + 1):
        if prime * prime > x:
            break
        while x % prime == 0:
            factors[prime] = factors.get(prime, 0) + 1
            x //= prime
    if x > 1:
        factors[x] = 1
    return factors


def build_tables(n):
    factors = {x: factorize(x) for x in range(1, n)}
    kernels = {x: prod(p for p, power in fila.items() if power % 2)
               for x, fila in factors.items()}
    divisors_of_square = {x: prod(2 * power + 1 for power in fila.values())
                          for x, fila in factors.items()}
    return kernels, divisors_of_square


def check_centers(n, kernel, divisor_counts):
    checked = 0
    for y, z in combinations(range(n), 2):
        distance = z - y
        compatible = [x for x in range(n) if x not in (y, z)
                      and kernel[abs(y - x)] == kernel[abs(z - x)]]
        assert all(distance % kernel[abs(y - x)] == 0 for x in compatible)
        assert len(compatible) <= 6 * divisor_counts[distance]
        checked += 1
    return checked


def check_weighted_host(host, kernel, bound):
    vertices = sorted(host)
    size = len(vertices)
    total = size * (size + 1) // 2
    mu = {x: Fraction(i + 1, total) for i, x in enumerate(vertices)}
    nu = {x: Fraction(size - i, total) for i, x in enumerate(vertices)}
    collisions = 0
    weighted = Fraction(0)
    palettes = {}
    for i, x in enumerate(vertices):
        rows = Counter(kernel[abs(x - y)] for y in vertices if x != y)
        collisions += sum(count * count for count in rows.values())
        palettes[x] = {s for s, _ in rows.most_common(i % 3 + 1)}
        target = Counter()
        for y in vertices:
            if x != y:
                target[kernel[abs(x - y)]] += nu[y]
        weighted += mu[x] * sum(mass * mass for mass in target.values())
    assert collisions <= size ** 2 * bound
    assert weighted <= sum(mass * mass for mass in nu.values()) + (bound - 1) * max(mu.values())
    covered = 0
    map_tests = 0
    for x, y in combinations(vertices, 2):
        difference = y - x
        if kernel[difference] in palettes[x] | palettes[y]:
            covered += 1
        for s in palettes[x] | palettes[y]:
            integer_difference = Fraction(s * difference, 4)
            if integer_difference.denominator == 1:
                value = integer_difference.numerator
                assert (isqrt(value) ** 2 == value) == (kernel[difference] == s)
                map_tests += 1
    assert covered ** 2 <= size ** 2 * bound * sum(map(len, palettes.values()))
    return map_tests


def check_random_characters(host, kernel, bits):
    vertices = sorted(host)
    half = len(vertices) // 2
    x, y = vertices[:half], vertices[half:2 * half]
    edges = [(i, j + half, kernel[v - u]) for i, u in enumerate(x) for j, v in enumerate(y)]
    classes = {s for _, _, s in edges}
    assert 1 not in classes
    primes = sorted(set().union(*(set(factorize(s)) for s in classes)))
    prime_bit = {p: 1 << i for i, p in enumerate(primes)}
    vectors = {s: sum(prime_bit[p] for p in factorize(s)) for s in classes}
    maps = 1 << len(primes)
    trials = maps ** bits
    per_vertex = [Counter() for _ in range(2 * half)]
    for a, b, s in edges:
        per_vertex[a][s] += 1
        per_vertex[b][s] += 1
    totals = Counter()
    totals2 = Counter()
    assessed = 0
    for chars in product(range(maps), repeat=bits):
        passes = {s for s, vector in vectors.items()
                  if all((char & vector).bit_count() % 2 == 0 for char in chars)}
        degree = [sum(count for s, count in histogram.items() if s in passes)
                  for histogram in per_vertex]
        assert sum(degree[:half]) == sum(degree[half:])
        for v, count in enumerate(degree):
            totals[v] += count
            totals2[v] += count * count
        assessed += 1
    assert assessed == trials
    p = Fraction(1, 1 << bits)
    for v, histogram in enumerate(per_vertex):
        mean = Fraction(totals[v], trials)
        variance = Fraction(totals2[v], trials) - mean * mean
        assert mean == p * half
        assert variance == p * (1 - p) * sum(degree * degree for degree in histogram.values())
    return assessed, len(per_vertex)


if __name__ == "__main__":
    n = 66
    kernels, divisors_of_square = build_tables(n)
    bound = 1 + 6 * max(divisors_of_square.values())
    centers = check_centers(n, kernels, divisors_of_square)
    capacities, hosts = exact_intervals(n)
    records = ((11, 2), (18, 2), (23, 2), (43, 1), (66, 1))
    assert all(check_record(capacities, m, slope) for m, slope in records)
    affine = sum(check_weighted_host(hosts[m], kernels, bound) for m, _ in records)
    trials = variances = 0
    for m, k in product((11, 13, 18), (1, 2)):
        a, b = check_random_characters(hosts[m], kernels, k)
        trials += a
        variances += b
    print(f"{centers} integer endpoint-pair wedge checks, five true left records, {affine} affine tests.")
    print(f"{trials} exact linear screen choices; {variances} exact degree means and variances.")
