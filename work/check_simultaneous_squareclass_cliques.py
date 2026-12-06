"""Exact finite checks for simultaneous clique obstructions to affine dilation."""

from itertools import combinations, product
from math import isqrt


CLIQUE = (0, 23_409, 34_225, 485_809)


def is_square(n):
    return isqrt(n) ** 2 == n


def least_prime(n):
    return next((p for p in range(2, isqrt(n) + 1) if n % p == 0), n)


def valuation(n, p):
    assert n != 0
    exponent = 0
    while n % p == 0:
        n //= p
        exponent += 1
    return exponent


def check_template(menu, seed):
    roots = tuple(isqrt(y - x) for x, y in combinations(CLIQUE, 2))
    weights = []
    witnesses = []
    scale = 1
    for d in menu:
        p = least_prime(d)
        witnesses.append(p)
        weights.append(d * scale)
        scale *= p ** (2 + 2 * max(valuation(root, p) for root in roots))

    modulus = (1 + max(CLIQUE) * sum(menu)) ** 2 * scale
    words = {
        word: sum(weight * digit for weight, digit in zip(weights, word))
        for word in product(CLIQUE, repeat=len(menu))
    }
    assert min(words.values()) == 0 and max(words.values()) < modulus
    assert is_square(modulus) and len(set(words.values())) == len(words)
    for (left, x), (right, y) in combinations(words.items(), 2):
        position = next(j for j, pair in enumerate(zip(left, right)) if pair[0] != pair[1])
        p = witnesses[position]
        witness = valuation(x - y, p)
        assert witness % 2 == 1 and witness < valuation(modulus, p)

    points = {(word, u): value + modulus * u for word, value in words.items() for u in seed}
    assert len(set(points.values())) == len(points)
    assert all(not is_square(abs(x - y)) for x, y in combinations(points.values(), 2))
    for index, d in enumerate(menu):
        fibres = {}
        for (word, u), point in points.items():
            key = (word[:index], word[index + 1 :], u)
            fibres.setdefault(key, []).append(point)
        assert 4 * len(fibres) == len(points)
        for fibre in fibres.values():
            assert len(fibre) == 4
            for x, y in combinations(fibre, 2):
                difference = abs(x - y)
                assert difference % d == 0 and is_square(difference // d)
                transformed_x = 9 * d * x + 11
                transformed_y = 9 * d * y + 11
                assert is_square(abs(transformed_x - transformed_y))
    return len(words), len(points)


if __name__ == "__main__":
    assert all(is_square(y - x) for x, y in combinations(CLIQUE, 2))
    assert check_template((2,), (0, 2, 5)) == (4, 12)
    assert check_template((2, 3, 5, 6, 7), (0, 2, 5, 7)) == (1024, 4096)
    print("Six square gaps, repeated-prime witnesses, and all five partitions of 4096 integer points verified.")
