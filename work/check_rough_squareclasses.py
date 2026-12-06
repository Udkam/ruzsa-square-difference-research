from cmath import exp
from fractions import Fraction
from functools import cache
from itertools import product
from math import gcd, isqrt, pi


def factor(n: int) -> list[tuple[int, int]]:
    factors = []
    p = 2
    while p * p <= n:
        exponent = 0
        while n % p == 0:
            n //= p
            exponent += 1
        if exponent:
            factors.append((p, exponent))
        p += 1
    if n > 1:
        factors.append((n, 1))
    return factors


@cache
def mobius(n: int) -> int:
    factors = factor(n)
    if any(exponent > 1 for _, exponent in factors):
        return 0
    return (-1) ** len(factors)


@cache
def divisors(n: int) -> tuple[int, ...]:
    ans = [1]
    for p, exponent in factor(n):
        ans = [d * p ** j for d in ans for j in range(exponent + 1)]
    return tuple(ans)


def ramanujan(modulus: int, d: int) -> int:
    return sum(t * mobius(modulus // t) for t in divisors(gcd(modulus, d)))


def check_parity() -> int:
    checks = 0
    for d in range(-480, 481):
        if not d:
            continue
        valuations = dict(factor(abs(d)))
        for primes in ((2, 3), (3, 5, 7), (2, 3, 5, 7, 11)):
            exponents = [valuations.get(p, 0) for p in primes]
            value = 1
            for p, exponent in zip(primes, exponents):
                value *= p ** (exponent // 2) if exponent % 2 == 0 else 0
            q_values = [1]
            for p, exponent in zip(primes, exponents):
                q_values = [q * p ** j for q in q_values
                            for j in range((exponent + 1) // 2 + 1)]
            actual = sum(Fraction(ramanujan(q * q, d), q) for q in q_values)
            assert actual == value, (d, primes, actual, value)
            checks += 1
    return checks


def gauss(a: int, modulus: int) -> complex:
    return sum(exp(2j * pi * (a * n * n % modulus) / modulus)
               for n in range(modulus)) / modulus


def check_modes() -> int:
    checks = 0
    for s, q in product((1, 2, 4, 8, 16, 20, 40), (1, 3, 5, 7, 9, 15)):
        if gcd(s, q) != 1:
            continue
        d = s * q * q
        for a in range(min(d, 17)):
            if gcd(a, d) != 1:
                continue
            a_s = a * pow(q * q, -1, s) % s
            a_q = a * pow(s, -1, q * q) % (q * q)
            assert abs(gauss(a_q, q * q) - 1 / q) < 1e-10
            assert abs(gauss(a, d) - gauss(a_s, s) / q) < 1e-10
            checks += 1
    return checks


def check_square_fibres() -> int:
    checks = 0
    for d in range(1, 161):
        squarefree_part = 1
        for p, e in factor(d):
            if e % 2:
                squarefree_part *= p
        step = d * squarefree_part
        assert isqrt(step) ** 2 == step
        assert all(isqrt(d * k) ** 2 != d * k for k in range(1, squarefree_part))
        for residue, width in product((0, d // 2, d - 1), (17, 155, 999)):
            points = set(range(residue, width, d))
            fibres = [range(residue + d * a, width, step) for a in range(squarefree_part)]
            assert points == set().union(*map(set, fibres))
            assert len(points) == sum(map(len, fibres))
            checks += 1
    return checks


if __name__ == "__main__":
    print(f"Checked {check_parity()} exact parity products, {check_modes()} CRT Gauss modes "
          f"and {check_square_fibres()} square-fibre partitions.")
