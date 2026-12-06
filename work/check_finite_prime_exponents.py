"""Finite checks for the local-square growth notes. No asymptotic claims."""

from itertools import combinations
from math import gcd


def local_square(d, p):
    assert d
    valuation = 0
    while d % p == 0:
        valuation += 1
        d //= p
    unit_ok = d % 8 == 1 if p == 2 else pow(d, (p - 1) // 2, p) == 1
    return valuation % 2 == 0 and unit_ok


def root_counts(q):
    tab = [0] * q
    for a in range(q):
        tab[a * a % q] += 1
    return tab


def layouts():
    examples = [
        (5, 1, [(a, 0) for a in range(25) if a % 5 in (0, 2)]),
        (3, 2, [(a, 1 - a % 3) for a in range(9) if a % 3 in (0, 1)]),
    ]
    for p, b, rows in examples:
        q = p * p
        tab = root_counts(q)
        for a, i in rows:
            for c, j in rows:
                assert a == c or not tab[(c - a) % q] or j < i
        points, width = [0], 1
        for h in range(1, 4):
            points = sorted(i * width * q + a + q * x
                            for a, i in rows for x in points)
            width *= b * q
            assert len(set(points)) == len(rows) ** h and max(points) < width
            assert all(not local_square(y - x, p) for x, y in combinations(points, 2))
        print("p, width, points", p, width, len(points))


def prefix_lifts():
    tests = 0
    for p, depth in [(2, 6), (3, 4), (5, 3), (7, 2)]:
        for h in range(1, depth + 1):
            q = p ** (2*h)
            tab = root_counts(q)
            for d in range(1-q, q):
                if d == 0 or not tab[d % q] or (p == 2 and abs(d) >= q//4):
                    continue
                for k in range(-2, 3):
                    assert local_square(d + k*q, p)
                    tests += 1
    print("local lift tests", tests)


def coprime_coefficients(limit=220):
    tables = [[]] + [root_counts(q) for q in range(1, limit + 1)]
    tests = 0
    for q in range(2, limit + 1):
        for u in range(1, q):
            if q % u == 0:
                tables[q] = [v - tables[u][i % u] for i, v in enumerate(tables[q])]
        for u in range(2, q):
            if q % u or gcd(u, q // u) != 1:
                continue
            for i, v in enumerate(tables[q]):
                assert v == tables[u][i % u] * tables[q//u][i % (q//u)]
                tests += 1
    print("multiplicativity tests", tests)


if __name__ == "__main__":
    layouts()
    prefix_lifts()
    coprime_coefficients()
