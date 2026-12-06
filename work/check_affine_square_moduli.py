"""Exhaustive local checks for affine transport modulo a square."""

from itertools import combinations
from math import gcd, isqrt, prod


def squarefree_parts(n):
    for u in range(isqrt(n), 0, -1):
        if n % (u*u) == 0:
            return n // (u*u), u


def unit_period(h):
    odd = h
    while odd % 2 == 0:
        odd //= 2
    factors = []
    n = odd
    for p in range(3, isqrt(odd)+1, 2):
        if n % p == 0:
            factors.append(p)
            while n % p == 0:
                n //= p
    if n > 1:
        factors.append(n)
    two = 1 if h % 2 else (4 if h % 4 else 8)
    return two * prod(factors)


def unpack(a, m):
    g = gcd(a, m)
    s, u = squarefree_parts(g)
    h = isqrt(m // (s*g))
    assert m == (s*u*h)**2 and gcd(a//g, s*h*h) == 1
    return s, u, h, a//g


def maximum(points, a, m):
    squares = {i*i % m for i in range(m)}
    for k in range(len(points), 0, -1):
        for subset in combinations(points, k):
            if all(a*(x-y) % m not in squares and a*(y-x) % m not in squares
                   for x, y in combinations(subset, 2)):
                return k
    return 0


def check_adaptive_choices():
    pairs = 0
    for p in [5, 13, 17, 29]:
        m = p*p
        squares = {x*x % m for x in range(m)}
        twist = next(v for v in range(1, p) if v % p not in {j*j % p for j in range(p)})
        for d in range(1, 2*m):
            if isqrt(d)**2 != d:
                assert any(t*d % m not in squares and -t*d % m not in squares
                           for t in [1, twist])
                pairs += 1
    # Three independent unit-square-class choices at 5,13,17.
    from itertools import product
    primes = [5, 13, 17]
    local = [{x*x % (p*p) for x in range(p*p)} for p in primes]
    twists = [[1, next(n for n in range(1, p) if n not in sq)]
              for p, sq in zip(primes, local)]
    menus = list(product(*twists))
    bad = {d: {i for i, vector in enumerate(menus)
               if all(t*d % (p*p) in sq for t, p, sq in zip(vector, primes, local))}
           for d in range(1, 20)}
    complete = 0
    for points in combinations(range(20), 4):
        excluded = set().union(*(bad[b-a] for a, b in combinations(points, 2)))
        assert len(excluded) <= 6 < len(menus)
        complete += 1
    print("two-point differences", pairs, "complete four-point inputs", complete)


def check_proportional_bound():
    B = 4
    L = 12
    H = B*B + 1
    squares_in_H = {j*j for j in range(1, B+1)}
    cap = next(k for k in range(H, 0, -1)
               if any(all(y-x not in squares_in_H for x,y in combinations(subset, 2))
                      for subset in combinations(range(H), k)))
    comparisons = tested = 0
    for q in range(1, 11):
        m = q*q
        squares = {v*v % m for v in range(m)}
        for a in range(m):
            s, _, h, unit = unpack(a, m)
            P = unit_period(h)
            t = (unit - 1) % P + 1
            period, step = s*P*L*L, s*t
            assert period // gcd(step, period) > B*B
            for j in range(1, B+1):
                for z in range(m // gcd(period, m)):
                    d = step*j*j + period*z
                    assert a*d % m in squares
                    comparisons += 1
            kept = []
            for x in range(period):
                if all(a*(x-y) % m not in squares and a*(y-x) % m not in squares
                       for y in kept):
                    kept.append(x)
            assert len(kept)*H <= period*cap
            tested += 1
    print("forced period congruences", comparisons, "residue density tests", tested,
          "exact D(17)", cap)


def main():
    differences = witnesses = independent_sets = 0
    for q in range(1, 26):
        m = q*q
        squares = {i*i % m for i in range(m)}
        for a in range(m):
            s, _, h, unit = unpack(a, m)
            hs = {i*i % (h*h) for i in range(h*h)}
            for d in range(m):
                prediction = d % s == 0 and unit*(d//s) % (h*h) in hs
                assert prediction == (a*d % m in squares)
                differences += 1
            period = unit_period(h)
            assert period <= 2*h
            start = (unit - 1) % period + 1
            four = [s*(start+j*period) for j in range(4)]
            assert max(four) <= 8*q
            assert all(a*d % m in squares for d in four)
            assert any(isqrt(d)**2 != d for d in four)
            witnesses += 1
            if q <= 9:
                points = [0, 2, 5, 7, 13, 15, 20]
                total = sum(maximum([(x-r)//s for x in points if x % s == r],
                                    unit, h*h) for r in range(s))
                assert total == maximum(points, a, m)
                independent_sets += 1
    print("congruences", differences, "four-term witnesses", witnesses,
          "exact retention tests", independent_sets)
    check_adaptive_choices()
    check_proportional_bound()


if __name__ == "__main__":
    main()
