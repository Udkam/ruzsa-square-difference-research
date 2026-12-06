"""Finite arithmetic and genuine-capacity tests of backward phase reuse."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import gcd, isqrt, prod
from random import Random

from check_directed_class_path_covers import two_layers
from check_stable_thin_wing_square_cuts import exact_intervals, maximum_matching


def square(n):
    return n >= 0 and isqrt(n) ** 2 == n


def square_free(points):
    return all(not square(abs(x - y)) for x, y in combinations(points, 2))


def divisor_count(n):
    return sum((1 if d * d == n else 2) for d in range(1, isqrt(n) + 1) if n % d == 0)


def omega(n):
    count = 0
    for p in range(2, isqrt(n) + 1):
        if n % p == 0:
            count += 1
            while n % p == 0:
                n //= p
    return count + (n > 1)


def count_backward_uses(points, phases, modulus=None):
    return {
        (a, b): sum(a - b > h and square(a - b - h) for h in phases)
        for a in points
        for b in points
        if a > b and (modulus is None or (a - b) % modulus == 0)
    }


def exact_moments(capacities, hosts):
    moments, short_bounds = 0, 0
    for length, root, width, offset in product((14, 23, 31, 48, 64, 73), (1, 3, 5, 9, 15), (2, 3, 5, 8), (1, 2, 4, 5)):
        points = hosts[length]
        phases = [offset + root * root * j for j in range(width) if j % 3 != 1]
        for start_modulus in (None, root * root):
            counts = count_backward_uses(points, phases, start_modulus)
            factorial = sum(k * (k - 1) for k in counts.values())
            raw_cap = sum(
                min(divisor_count(root * root * m), isqrt(root * root * m))
                for m in range(1, width)
            )
            assert factorial <= 2 * len(points) * capacities[width] * raw_cap
            moments += 1
            if start_modulus is None or gcd(root, offset) != 1:
                continue
            cap = (2 ** (1 + omega(root))) * len(points) * capacities[width] * sum(
                divisor_count(m) for m in range(1, width)
            )
            assert factorial <= cap
            moments += 1
            for v in (2, 3, 5, 8, 11):
                short = sum(k for (a, b), k in counts.items() if a - b < root * root * v)
                assert short * short <= len(points) * capacities[v] * (short + cap)
                short_bounds += 1
    return moments, short_bounds


def verify_planting(capacities, hosts):
    checked = 0
    rng = Random(30)
    for large_n, prime, stride in product((2**24, 2**25), (3, 7, 11), (1, 5)):
        squares_p = {i * i % prime for i in range(prime)}
        pool = set()
        while len(pool) < 76:
            h = stride * rng.randrange(1, large_n // (2 * stride))
            if h % prime not in squares_p:
                pool.add(h)
        aux = max((5, 13, 17), key=lambda q: sum(h % q != 0 for h in pool))
        good_h = [h for h in pool if h % aux != 0]
        assert 2 * len(good_h) >= len(pool)
        squares_q = {i * i % aux for i in range(aux)}
        roots = range(isqrt(large_n) // 4, isqrt(large_n) // 2 + 1)
        full_counts = Counter()
        for h in good_h:
            for r in roots:
                d = h + r * r
                if d % (prime * prime) == 0 and d % aux not in squares_q:
                    full_counts[d] += 1
        assert full_counts
        d, reuse = full_counts.most_common(1)[0]
        assert 16 * d >= large_n and 4 * d <= 3 * large_n
        phases = [h for h in pool if d > h and square(d - h)]
        assert len(phases) >= reuse

        guard_primes = (3, 7)
        guard = prod(guard_primes)
        scale = aux * guard
        host_width = min(len(capacities) - 1, large_n // (32 * scale * scale))
        assert host_width > 0
        template = {scale * scale * x for x in hosts[host_width]}
        assert len(template) == capacities[host_width]
        background = {43 * i * 53 * 53 for i in range(43)}
        assert max(background) < large_n and square_free(background)
        signed_squares = {sign * i * i % guard for i in range(guard) for sign in (-1, 1)}
        removed = [
            {x for x in background if (x - t) % guard in signed_squares or (x - t - d) % guard in signed_squares}
            for t in range(guard)
        ]
        assert Fraction(sum(map(len, removed)), guard) <= 4 * (Fraction(2, 3) ** len(guard_primes)) * len(background)
        t = min(range(guard), key=lambda shift: len(removed[shift]))
        low = {x + t for x in template}
        high = {x + d for x in low}
        assert low.isdisjoint(high)
        planted = (background - removed[t]) | low | high
        assert min(planted) >= 0 and max(planted) < large_n and square_free(planted)
        for h in phases[:4]:
            graph = two_layers(planted, h)
            assert all(x in graph[x + d] for x in low)
            residual = {a: targets - low for a, targets in graph.items() if a not in high}
            assert len(maximum_matching(residual)) + len(low) >= len(maximum_matching(graph)) - len(low)
            checked += len(low)
    return checked


def verify_wide_phase_pairs(capacities, hosts):
    constructions = 0
    for length, prime in product((23, 31, 48, 64, 73), (3, 7)):
        points = hosts[length]
        p2 = prime * prime
        width = length // p2
        if width == 0:
            continue
        short_cap = capacities[(2 * width + p2 - 1) // p2]
        fibres = [[x for x in sorted(points) if x % p2 == r] for r in range(p2)]
        actual_long = sum(a - b >= 2 * width for cell in fibres for b, a in combinations(cell, 2))
        small = sum(a - b < 2 * width for cell in fibres for b, a in combinations(cell, 2))
        assert small <= len(points) * short_cap
        assert 2 * p2 * actual_long >= len(points) ** 2 - p2 * len(points) - 2 * p2 * len(points) * short_cap
        paired = []
        for cell in fibres:
            half = len(cell) // 2
            if half >= short_cap:
                paired.extend(zip(cell[:half], cell[half:2 * half]))
        assert all(a - b >= 2 * width for b, a in paired)
        assert len({x for edge in paired for x in edge}) == 2 * len(paired)
        assert 2 * len(paired) >= len(points) - 2 * p2 * short_cap
        constructions += 1

    root_intervals = 0
    for length, prime, weight in product((2**24, 2**27, 2**30), (3, 7, 11), (3, 4, 5, 6, 7)):
        p2 = prime * prime
        width = length // p2
        d = p2 * (length * weight // (8 * p2))
        assert d >= 2 * width
        nonres = next(h for h in range(1, prime) if h not in {x * x % prime for x in range(prime)})
        chosen = next(r for r in range(p2) if (r * r + nonres) % p2 == 0)
        lower = isqrt(d - width - 1) + 1
        upper = isqrt(d - 1)
        r_start = lower + ((chosen - lower) % p2)
        phases = [d - r * r for r in range(r_start, upper + 1, p2)]
        assert len(phases) >= (upper - lower + 1) // p2
        assert all(1 <= h <= width and (h - nonres) % p2 == 0 and square(d - h) for h in phases)
        root_intervals += 1
    return constructions, root_intervals


if __name__ == "__main__":
    capacities, hosts = exact_intervals(73)
    moments, short_bounds = exact_moments(capacities, hosts)
    planted = verify_planting(capacities, hosts)
    exact_pairings, roots = verify_wide_phase_pairs(capacities, hosts)
    print(f"{moments} genuine extremizer factorial moments and {short_bounds} local matrix-mass checks")
    print(f"{planted} prescribed disjoint backward edges across CRT-guarded hosts")
    print(f"{exact_pairings} exact fibre-block pairings and {roots} wide-phase root intervals")
