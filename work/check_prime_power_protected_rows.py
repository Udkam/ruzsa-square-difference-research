"""Exact small-instance checks for prime-power-protected rectangles."""
from itertools import combinations, product
from math import isqrt, prod


def valuation(x, p):
    assert x > 0
    exponent = 0
    while x % p == 0:
        exponent += 1
        x //= p
    return exponent


def is_square(x):
    return x >= 0 and isqrt(x) ** 2 == x


def digit_rows(p, levels):
    return {
        sum(d * p ** (2 * i + 1) for i, d in enumerate(digits))
        for digits in product(range(p), repeat=levels)
    }


def local_test(p, h, levels):
    scale = p ** levels
    modulus = scale ** 2
    squares = {i * i % modulus for i in range(modulus)}
    shifts = {h * i * i % modulus for i in range(modulus) if i % scale}
    allowed = set(range(modulus)) - {
        (sq - shift) % modulus for sq in squares for shift in shifts
    }
    expected = {0} | {d for d in range(1, modulus) if valuation(d, p) % 2}
    assert allowed == expected
    rows = digit_rows(p, levels)
    assert len(rows) == scale
    assert all((s - r) % modulus in allowed for r, s in combinations(rows, 2))
    return len(allowed)


def edges(points):
    return {(i, j) for i, j in combinations(range(len(points)), 2)
            if is_square(abs(points[i] - points[j]))}


def integer_test(primes, high):
    scale = prod(primes)
    width = 8 * scale ** 2
    seed = (0, 2, 5, 7)
    assert not edges(seed)
    assert not edges(high)
    residues = [r for r in range(scale ** 2)
                if all(r % (p * p) in digit_rows(p, 1) for p in primes)]
    assert len(residues) == scale
    for a, b in combinations(high, 2):
        assert any(pow(b - a, (p - 1) // 2, p) == p - 1 for p in primes)
    labels = list(product(residues, seed, high))
    good, partial, copies = [], [], []
    for q in range(isqrt(width - 1) + 1, isqrt(2 * width) + 1):
        points = [r + scale ** 2 * x + q * q * b for r, x, b in labels]
        assert len(points) == len(set(points))
        actual = edges(points)
        if all(q % p for p in primes):
            assert not actual
            good.append(q)
        elif q % scale == 0:
            basic = list(product(seed, high))
            small = edges([x + (q // scale) ** 2 * b for x, b in basic])
            expected = {(t * len(basic) + i, t * len(basic) + j)
                        for t in range(scale) for i, j in small}
            assert actual == expected
            copies.append((q, len(actual)))
        else:
            partial.append((q, len(actual)))
    print(f"N={width}, Q={scale}, labels={len(labels)}, "
          f"good={len(good)}, partial={len(partial)}, copies={copies}")


if __name__ == "__main__":
    for p, h, j in ((5, 2, 1), (5, 2, 2), (7, 3, 1), (7, 3, 2), (11, 2, 1)):
        count = local_test(p, h, j)
        print(f"p={p}, h={h}, j={j}, admissible residues={count}")
    integer_test((5,), (0, 2))
    integer_test((5, 7), (0, 2, 5))
