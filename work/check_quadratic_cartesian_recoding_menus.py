"""Recompute elementary quadratic witnesses in prescribed square fibres."""

from itertools import combinations, product
from math import isqrt


def square(value):
    value = abs(value)
    return value > 0 and isqrt(value) ** 2 == value


def squarefree_part(value):
    value = abs(value)
    for root in range(isqrt(value), 0, -1):
        if value % (root * root) == 0:
            return value // (root * root)
    raise AssertionError("expected a positive value")


def pure_witness(a, b):
    a, b = (a, b) if a > 0 else (-a, -b)
    modulus, prime = 2 * a, 101
    z0 = 1 if a % 2 == 0 else a + 1
    nu = next(x for x in range(1, prime) if pow(x, (prime - 1) // 2, prime) == prime - 1)

    def step(sign):
        d0 = b * pow(sign * z0 * z0 - a, -1, modulus) % modulus
        return d0 + modulus * ((nu - d0) * pow(modulus, -1, prime) % prime)

    d = step(-1)
    if b < 0 and -(a * d + b) >= modulus * modulus * d:
        sign = -1
        cap = isqrt(-(a * d + b) // d)
        root = cap - (cap - z0) % modulus
    else:
        sign = 1
        d = step(1)
        floor_arg = max(0, (a * d + b - 1) // d)
        minimum = isqrt(floor_arg) + 1
        root = minimum + (z0 - minimum) % modulus
    x, remainder = divmod(d * (sign * root * root - a) - b, modulus)
    assert not remainder and root > 0 and x >= 0 and not square(d)
    assert a * (x + d) ** 2 + b * (x + d) - (a * x * x + b * x) == sign * (d * root) ** 2
    return x, x + d


def mixed_witness(e, b, n, q):
    step = e * q
    lower = max(isqrt(q) + 1, isqrt(100 * q * abs(b) // n) + 1)
    congruence = 10 * abs(e)
    s = lower + (1 - lower) % congruence
    y0 = -b * pow(step, -1, s * s) % (s * s)
    m0 = (step * y0 + b) // (s * s)
    assert step * y0 + b == m0 * s * s
    k0 = 0
    if abs(m0) < 4 * step * step:
        k0 = (4 * step * step + abs(m0) + abs(step) - 1) // abs(step)
    for k in (k0, k0 + 1):
        value = m0 + step * k
        if value and not square(value):
            return squarefree_part(value), y0 + s * s * k
    raise AssertionError("consecutive magnitudes cannot both be squares")


def value(coefficients, x, y):
    a, c, e, b, d = coefficients
    return a * x * x + c * y * y + e * x * y + b * x + d * y


def check(q, n, coefficients, u, v):
    a, c, e, b, d = coefficients
    if a:
        lo, hi = pure_witness(a * q, 2 * a * u + e * v + b)
        xvalues, yvalues = (u + q * lo, u + q * hi), (v,)
        old, new = (xvalues[0], v), (xvalues[1], v)
    elif c:
        lo, hi = pure_witness(c * q, 2 * c * v + e * u + d)
        xvalues, yvalues = (u,), (v + q * lo, v + q * hi)
        old, new = (u, yvalues[0]), (u, yvalues[1])
    else:
        dx, y = mixed_witness(e, e * v + b, n, q)
        xvalues, yvalues = (u, u + q * dx), (v + q * y,)
        old, new = (xvalues[0], yvalues[0]), (xvalues[1], yvalues[0])
    assert all(0 <= x < n for x in (*xvalues, *yvalues))
    assert not any(square(y - x) for xy in (xvalues, yvalues) for x, y in combinations(xy, 2))
    assert square(value(coefficients, *new) - value(coefficients, *old))
    return xvalues, yvalues


def main():
    digits = [i + 5 * j for i in (0, 2) for j in range(5)]
    quadratic = ((1, 0, 2), (-3, 0, -2), (0, 2, 1), (0, -1, 0), (0, 0, 3), (0, 0, -2))
    menu = [(*coefficients, b, d) for coefficients, b, d in
            product(quadratic, (-10**9, -63, 0, 67, 10**9), (-53, 0, 10**9))]
    comparisons = 0
    for q in (625, 15625):
        words = [0]
        place = 1
        while place < q:
            words = [word + place * digit for word, digit in product(words, digits)]
            place *= 25
        n = 10**6 * q**3
        xs, ys = set(), set()
        for index, coefficients in enumerate(menu):
            xrow, yrow = check(q, n, coefficients, words[index], words[-index - 1])
            xs.update(xrow)
            ys.update(yrow)
        for seeds in (xs, ys):
            for x, y in combinations(seeds, 2):
                assert not square(y - x)
                comparisons += 1
    print(f"{2 * len(menu)} exact CRT witnesses and {comparisons} shared seed differences checked")


if __name__ == "__main__":
    main()
