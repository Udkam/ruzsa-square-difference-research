"""Integer checks for square-conductor projections and their joint moments."""

from collections import Counter
from fractions import Fraction
from itertools import combinations_with_replacement, product
from math import floor, isqrt, lcm, prod


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def mobius_table(limit):
    mu = [0, 1]
    for h in range(2, limit + 1):
        mu.append(-sum(mu[d] for d in divisors(h) if d < h))
    return mu


def projection(q, row, h, mu):
    """Integer table for q² times the primitive projection at h."""
    out = [0] * (h*h)
    for d in divisors(h):
        counts = Counter(i % (d*d) for i, v in enumerate(row) if v)
        for i in range(h*h):
            out[i] += mu[h//d] * d*d * counts[i % (d*d)]
    return out


def check_projections():
    digit = [5*k+a for k in range(5) for a in (0, 2)]
    e = [a+25*b for a, b in product(digit, repeat=2)]
    assert not any(isqrt(abs(a-b))**2 == abs(a-b) for i, a in enumerate(e) for b in e[:i])
    mu = mobius_table(14)
    checks = 0
    for q in range(2, 15):
        counts = Counter(x % (q*q) for x in e)
        for threshold in (1, 2, 3, 5, 8):
            row = [counts[i] >= threshold for i in range(q*q)]
            tables = {h: projection(q, row, h, mu) for h in divisors(q)}
            assert all(sum(table[i % (h*h)] for h, table in tables.items())
                       == q*q*row[i] for i in range(q*q))
            for d in divisors(q):
                heavy = Counter(i % (d*d) for i, value in enumerate(row) if value)
                maximum_fibre = max(Counter(x % (d*d) for x in e).values())
                # Exact finite form before the true row capacity replaces maximum_fibre.
                left = sum(d*d*heavy[x % (d*d)] for x in e)
                assert left <= d*d * sum(row) * maximum_fibre
                checks += 1
    return checks


def unique_maximal_valuation(hs):
    for prime in (2, 3):
        values = []
        for h in hs:
            v = 0
            while h % prime == 0:
                h //= prime
                v += 1
            values.append(v)
        if max(values) and values.count(max(values)) == 1:
            return True
    return False


def check_joint_moments():
    mu = mobius_table(8)
    entries = []
    for q in (2, 3, 4, 6, 8):
        row = [((i*i+3*i+q) % 11 < 5) or i == q+1 for i in range(q*q)]
        for h in divisors(q):
            if h > 1:
                entries.append((q, h, projection(q, row, h, mu)))
    period = lcm(*(h*h for _, h, _ in entries))
    forbidden = 0
    allowed_nonzero = 0
    for word in combinations_with_replacement(entries, 4):
        hs = [h for _, h, _ in word]
        total = sum(prod(table[x % (h*h)] for _, h, table in word) for x in range(period))
        if unique_maximal_valuation(hs):
            assert total == 0
            forbidden += 1
        elif total:
            assert lcm(*hs)**2 <= prod(hs)
            allowed_nonzero += 1
    return period, forbidden, allowed_nonzero


def check_margins():
    gamma = Fraction(75807627, 100000000)
    theta = Fraction(1, 400)
    k = floor((1-gamma)/theta + 2) + 1
    assert k == 99 and k < gamma/(3*theta)
    k = 100
    assert 1 + 2*theta - k*theta == Fraction(755, 1000)
    assert 3*k*theta == Fraction(75, 100) < gamma
    assert theta < (4*gamma-3)/9
    theta, k = Fraction(1, 100), 25
    assert theta < (4*gamma-3)/(9-8*gamma)
    assert (1-gamma)*(1+2*theta)/theta < k < gamma*(1+2*theta)/(3*theta)
    assert 1 + 2*theta - k*theta == Fraction(77, 100) < gamma*(1+2*theta)
    assert 3*k*theta == Fraction(75, 100) < gamma*(1+2*theta)


if __name__ == "__main__":
    print("integer conditional projections and fibre bounds:", check_projections())
    print("joint period, zero fourth moments, nonzero allowed moments:", check_joint_moments())
    check_margins()
    print("rational exponent comparisons: passed")
