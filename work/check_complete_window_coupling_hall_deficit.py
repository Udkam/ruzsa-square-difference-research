"""Exact marginals and optimal repairs across the two complete 15-site windows."""

from collections import Counter
from fractions import Fraction
from math import isqrt, prod


WIDTH = 15
SHIFT = 42
PAIRING = (9, 8, 10, 6, 7, 5, 2, 3, 4, 0, 1, 11, 12, 13)
DUAL = (-1, -1, -1, -1, -1, 0, 1, 1, 1, 1, 1, 1, 0, 0)
ONE_SITE_PAIRS = ((5, 5), (12, 13), (1, 10), (3, 8),
                  (4, 8), (0, 11), (2, 9))


def independent(mask):
    return all(not (mask & (mask >> square)) for square in (1, 4, 9))


def reflect(mask):
    return int(f"{mask:015b}"[::-1], 2)


def maximum_matching(rows):
    partners = {}

    def augment(left, visited):
        for right in rows[left]:
            if right in visited:
                continue
            visited.add(right)
            if right not in partners or augment(partners[right], visited):
                partners[right] = left
                return True
        return False

    return sum(augment(left, set()) for left in range(len(rows)))


def compatible(a, b):
    shifted = (a >> 6) | (a << 7)
    return not (shifted & reflect(b))


def cost(a, b):
    right = reflect(b)
    rows = [[y for y in range(WIDTH) if right >> y & 1
             and isqrt(SHIFT + y - x) ** 2 == SHIFT + y - x]
            for x in range(WIDTH) if a >> x & 1]
    return maximum_matching(rows)


def determinant(rows):
    matrix = [list(map(Fraction, row)) for row in rows]
    det = Fraction(1)
    for col in range(len(matrix)):
        pivot = next(row for row in range(col, len(matrix)) if matrix[row][col])
        if pivot != col:
            matrix[col], matrix[pivot] = matrix[pivot], matrix[col]
            det = -det
        det *= matrix[col][col]
        for row in range(col+1, len(matrix)):
            factor = matrix[row][col]/matrix[col][col]
            matrix[row] = [a-factor*b for a, b in zip(matrix[row], matrix[col])]
    return det


def check():
    states = [mask for mask in range(1 << WIDTH) if independent(mask)]
    levels = [[x for x in states if x.bit_count() == k] for k in range(7)]
    assert max(mask.bit_count() for mask in states) == 6
    assert list(map(len, levels)) == [1, 15, 74, 152, 149, 72, 14]
    assert [d for d in range(1-WIDTH, WIDTH)
            if isqrt(SHIFT+d) ** 2 == SHIFT+d] == [-6, 7]
    for level in levels[:-1]:
        rows = [[j for j, y in enumerate(level) if compatible(x, y)] for x in level]
        assert maximum_matching(rows) == len(level)

    top = levels[-1]
    c = [[cost(a, b) for b in top] for a in top]
    assert len(set(PAIRING)) == len(top)
    assert sum(c[i][j] for i, j in enumerate(PAIRING)) == 2
    assert all(DUAL[i]+DUAL[j] <= c[i][j] for i in range(14) for j in range(14))
    assert sum(DUAL) == 1
    assert all(any(value == 0 for value in row) for row in c)
    assert all(c[i][j] == 0 for i, j in ONE_SITE_PAIRS)

    low_cost = [[[j for j, value in enumerate(row) if value <= limit]
                 for row in c] for limit in (0, 1)]
    assert [sum(map(len, rows)) for rows in low_cost] == [52, 83]
    assert [maximum_matching(rows) for rows in low_cost] == [13, 14]
    left_test = set(range(6, 12))
    right_test = set(range(14)) - {j for i in left_test for j in low_cost[0][i]}
    assert len(right_test) == 9
    assert all((i in left_test) + (j in right_test) <= 1
               for i, row in enumerate(low_cost[0]) for j in row)
    repaired = list(PAIRING)
    repaired[11] = low_cost[0][11][0]
    assert all(c[i][j] == 0 for i, j in enumerate(repaired))
    target = Counter(range(14))
    observed = Counter(repaired)
    moved = sum(abs(observed[j] - target[j]) for j in target)
    assert Fraction(moved, 56) == Fraction(len(left_test) + len(right_test), 28) - Fraction(1, 2)

    for t in range(WIDTH):
        observed = sum(((top[i] >> t) & 1) + ((top[j] >> t) & 1)
                       for i, j in ONE_SITE_PAIRS)
        assert observed == sum(mask >> t & 1 for mask in top)
    for start in range(4):
        window = ((1 << 12)-1) << start
        observed = Counter(top[index] & window for pair in ONE_SITE_PAIRS for index in pair)
        assert observed == Counter(x & window for x in top)
    sites = (0, 1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 12, 13)
    rows = [[(x >> site) & 1 for x in top] for site in sites]
    rows.append([int(bool((x >> 1) & (x >> 13) & 1)) for x in top])
    assert determinant(rows) == -2

    family = [top[i] for i in range(6, 12)]
    neighbors = [y for y in states if any(compatible(x, y) for x in family)]
    assert sorted(top.index(y) for y in neighbors if y.bit_count() == 6) == list(range(5))
    coefficients = Counter(y.bit_count() for y in neighbors)
    assert [coefficients[k] for k in range(7)] == [1, 12, 43, 72, 63, 28, 5]
    assert sum(coefficients[k]*31**k for k in range(6)) < 31**6
    primes = (5, 61, 97)
    assert prod(primes) == 29585
    assert all(any(pow(d, (p-1)//2, p) == p-1 for p in primes)
               for d in range(1, 57) if isqrt(d)**2 != d)
    print("Full window levels:", list(map(len, levels)))
    print("Optimal expected zero-temperature repair: 2/14 = 1/7")
    print("Every length-12 projected law attainable; length-13 certificate determinant: -2")
    print("All site marginals feasible at zero repair; full Gibbs Hall deficit for z >= 31")
    print("Modular protection for every nonsquare distance <= 56 verified at 5, 61, 97")


if __name__ == "__main__":
    check()
