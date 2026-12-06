"""Enumerate actual nonsquare high quotients from consecutive root representatives."""

from collections import defaultdict
from itertools import combinations, product
from math import isqrt


def square(value):
    return isqrt(value) ** 2 == value


def check_modulus(m):
    quotients = defaultdict(set)
    cases = degeneracies = 0
    for residue in range(m):
        d0 = residue * residue % m
        differences = (d0, d0 - m) if d0 else (0,)
        for d in differences:
            cases += 1
            first, second = residue + m, residue + 2 * m
            h0, h1 = (first * first - d) // m, (second * second - d) // m
            assert d + m * h0 == first**2 and d + m * h1 == second**2
            assert m <= h0 < h1 < 9 * m
            if square(h0) and square(h1):
                u, v = isqrt(h0), isqrt(h1)
                assert 4 * d == ((v - u)**2 - m) * ((v + u)**2 - m)
                assert d == 0 and m == (v - u)**2
                degeneracies += 1
                continue
            h = h1 if square(h0) else h0
            assert not square(h) and h not in quotients[d]
            quotients[d].add(h)

            left, right = max(0, -d), max(0, d) + m * h
            assert 0 <= left < m and 0 <= right - m * h < m
            assert square(right - left)

    if not square(m):
        assert quotients[0] and all(square(m * h) for h in quotients[0])
    return cases, degeneracies, sum(map(len, quotients.values()))


def check_two_phases():
    width = 1 << 16
    planted = set()
    assignments = 0
    for coefficient, core in ((6, 6), (28, 7), (10, 10), (45, 5)):
        assert square(coefficient * core)
        for _ in range(3):
            candidates = (tuple(start + j * core for j in range(5))
                          for start in range(width - 4 * core))
            patch = next(row for row in candidates
                         if all(not square(abs(x - y)) for x in row for y in planted))
            assert all(not square(y - x) for x, y in combinations(patch, 2))
            planted.update(patch)
            for coloring in product((0, 3), repeat=5):
                positions = [coefficient * y + phase for y, phase in zip(patch, coloring)]
                assert len(set(positions)) == 5
                assert any(square(y - x) and coloring[i] == coloring[j]
                           for (i, x), (j, y) in combinations(enumerate(positions), 2))
                assignments += 1
    assert len(planted) == 60
    assert all(not square(y - x) for x, y in combinations(sorted(planted), 2))
    return len(planted), assignments


if __name__ == "__main__":
    limit = 600
    cases, degeneracies, edges = map(sum, zip(*(check_modulus(m) for m in range(1, limit + 1))))
    print("Integer moduli, signed root classes, degenerate cases, selected physical edges:",
          limit, cases, degeneracies, edges)
    print("Common square-difference-free support and two-phase assignments:", check_two_phases())
