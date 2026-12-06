"""Exact cutoff-model and integer-square checks for three hidden prime conditions."""
from fractions import Fraction
from itertools import combinations, product
from math import gcd, isqrt, prod


def prime_factors(n):
    return [p for p in range(2, n + 1)
            if n % p == 0 and all(p % x for x in range(2, isqrt(p) + 1))]


def factor_value(delta, p):
    if delta % p and pow(delta % p, (p - 1) // 2, p) == 1:
        return Fraction(p + 1, p - 1)
    return Fraction(-1)


def is_nonsquare_mod(n, p):
    return pow(n % p, (p - 1) // 2, p) == p - 1


def best_window(seed, predicate, period):
    return max(([x + t for x in seed if predicate(x + t)] for t in range(period)),
               key=len)


def check():
    primes = (3, 5, 7)
    cutoff = 35
    period = 8 * prod(primes)
    digit = [5 * i + b for i in range(5) for b in (0, 2)]
    seed = [x + 25 * y + 625 * z for x, y, z in product(digit, repeat=3)]
    left = best_window(seed, lambda x: x % 8 == x % 7 == 0 and
                       all(is_nonsquare_mod(-x, p) for p in (3, 5)), period)
    right0 = best_window(seed, lambda x: x % 8 == 1 and x % 15 == 0
                         and is_nonsquare_mod(x, 7), period)
    denominators = [(q, prime_factors(q)) for q in range(1, cutoff + 1, 2)]
    denominators = [(q, ps) for q, ps in denominators if prod(ps) == q]
    tables = {q: [prod(factor_value(z, p) for p in ps) for z in range(q)]
              for q, ps in denominators}
    count = len(left) * len(right0)
    for j in range(30, 231):
        right = [y + j * period for y in right0]
        assert max(left) < min(right)
        differences = [y - x for x, y in product(left, right)]
        values = {q: sum(table[z % q] for z in differences)
                  for q, table in tables.items()}
        assert sum(values[q] for q in values if prod(primes) % q == 0) == count
        scaled = sum(values.values()) / Fraction(count)
        if scaled >= 1:
            all_points = left + right
            assert all(isqrt(abs(x - y)) ** 2 != abs(x - y)
                       for x, y in combinations(all_points, 2))
            print(f"H={cutoff}, M={prod(primes)}, |F|={len(left)}, |J|={len(right)}")
            print(f"separation={j}*{period}, all {count} cross pairs checked")
            print(f"normalized full model={scaled}, subset-of-M terms=1")
            return
    raise AssertionError("no positive model found in the tested shifts")


if __name__ == "__main__":
    check()
