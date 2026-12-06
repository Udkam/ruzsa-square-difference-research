"""Exact checks for the two-point square rows and a proper three-dimensional cube."""

from itertools import combinations, product
from math import gcd, isqrt


def capacity_tables(n, prime):
    assert prime > n and all(prime % k for k in range(2, isqrt(prime) + 1))
    host = [prime * x for x in range(n)]
    assert all(isqrt(y - x) ** 2 != y - x for x, y in combinations(host, 2))
    square_edges = [(x, y, y - x) for x, y in combinations(range(n), 2)
                    if isqrt(y - x) ** 2 == y - x]
    d = [0] * (n + 1)
    h = [0] * (n + 1)
    for mask in range(1 << n):
        size = mask.bit_count()
        span = mask.bit_length()
        edges = sorted(((length, x, y) for x, y, length in square_edges
                        if (mask >> x) & (mask >> y) & 1))
        if not edges:
            for width in range(span, n + 1):
                d[width] = max(d[width], size)
        used = set()
        first_collision = n + 1
        for length, x, y in edges:
            if x in used or y in used:
                first_collision = length
                break
            used.update((x, y))
        for q in range(1, first_collision):
            h[q] = max(h[q], size)
    for q in range(1, n + 1):
        assert ((n // q + 1) // 2) * d[q] <= h[q] <= 2 * ((n + q - 1) // q) * d[q]
    return d[1:], h[1:]


def check_overlap():
    total = 0
    for a, b in combinations(range(7), 2):
        for r, s, tx, ty in product(range(1, 8), range(1, 8), range(8), range(8)):
            if (r, tx) == (s, ty):
                continue
            left = {tx + r * a, tx + r * b}
            right = {ty + s * a, ty + s * b}
            if left.isdisjoint(right):
                continue
            points = sorted(left | right)
            # Equal outputs at both endpoints would force equal positive affine maps.
            assert len(points) == 3
            g = gcd(points[1] - points[0], points[2] - points[0])
            height = max(r, s) // gcd(r, s)
            assert (points[-1] - points[0]) // g <= 2 * height
            total += 1
    return total


def find_cube():
    digits = [5 * i + j for i in range(5) for j in (0, 2)]
    host = {a + 25 * b for a, b in product(digits, repeat=2)}
    assert all(isqrt(y - x) ** 2 != y - x for x, y in combinations(sorted(host), 2))
    starts, shape = host, {0}
    steps = []
    for modulus in (1, 4, 9):
        excluded = {b - a for a, b in product(shape, repeat=2)}
        available = []
        for step in range(modulus, max(starts) - min(starts) + 1, modulus):
            if step in excluded:
                continue
            surviving = {a for a in starts if a + step in starts}
            if surviving:
                available.append((step, surviving))
        step, starts = max(available, key=lambda item: len(item[1]))
        steps.append(step)
        shape |= {x + step for x in shape}
    assert len(shape) == 8 and all(start + x in host for start in starts for x in shape)
    return min(starts), steps, len(starts)


if __name__ == "__main__":
    print("Two-row collisions:", check_overlap())
    print("D(1..16) and H(16,1..16):", capacity_tables(16, 17))
    print("Cube (start, directions, copies):", find_cube())
