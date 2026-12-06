"""Verify actual projected square edges and the stronger prefix selector."""

from itertools import product
from math import isqrt

from check_first_square_capacity_increment import clique_search


ALPHABET = (0, 2, 8, 10, 13, 15, 21, 23)
BASE = 25


def words(alphabets):
    return {sum(digit * BASE**place for place, digit in enumerate(word))
            for word in product(*alphabets)}


def square_edges(host):
    roots = [root**2 for root in range(1, isqrt(max(host) - min(host)) + 1)]
    for low in host:
        for square in roots:
            if low + square in host:
                yield low, low + square, isqrt(square)


def projected_first_block(host):
    projected = set()
    for low, high, _ in square_edges(host):
        if low % 5 != high % 5:
            projected.add(tuple(sorted((low % 5, high % 5))))
        else:
            assert low % 25 == high % 25
    return projected


def best_low_alphabet(edges):
    best = 0
    for keep in product((False, True), repeat=5):
        if all(not (keep[i] and keep[j]) for i, j in edges):
            best = max(best, sum(keep[digit % 5] for digit in ALPHABET))
    return best


def verify_words():
    _, _, exists = clique_search(BASE)
    assert exists((1 << BASE) - 1, 10)
    assert not exists((1 << BASE) - 1, 11)
    assert not list(square_edges(set(ALPHABET)))
    exact_two = words([ALPHABET] * 2)
    for low, high, root in ((396, 540, 12), (377, 546, 13), (383, 527, 12)):
        assert low in exact_two and high in exact_two and high - low == root**2

    expected = {(0, 1), (1, 2), (2, 3)}
    restricted = tuple(digit for digit in ALPHABET if digit % 5 in (0, 3))
    counts = []
    for depth in (1, 2, 3):
        original = words([ALPHABET] * depth)
        edges = projected_first_block(original)
        assert edges == (expected if depth > 1 else set())
        assert best_low_alphabet(edges) == (6 if depth > 1 else 8)
        kept = words([restricted] * (depth - 1) + [ALPHABET])
        assert len(kept) == 8 * 6**(depth - 1)
        assert not list(square_edges(kept))
        counts.append(len(kept))
    return counts


def verify_complementary_square_residues():
    total = 0
    for exponent in range(1, 7):
        modulus = 5**(2 * exponent)
        residues = set()
        coordinates = [(1, 0)]
        for _ in range(2 * exponent):
            a, b = coordinates[-1]
            coordinates.append((a - 2 * b, 2 * a + b))
        for valuation in range(exponent):
            a, b = [x * 5**valuation for x in coordinates[2 * (exponent - valuation)]]
            assert a**2 + b**2 == modulus and a % 5**(valuation + 1) and b % 5**(valuation + 1)
            residues.update((a**2, b**2))
        actual = set()
        for a in range(1, isqrt(modulus) + 1):
            counterpart = modulus - a**2
            if counterpart > 0 and isqrt(counterpart)**2 == counterpart:
                actual.add(a**2)
        assert residues == actual and len(residues) == 2 * exponent
        total += len(residues)
    return total


if __name__ == "__main__":
    print(f"D(25)=10; improved genuine selector counts: {verify_words()}.")
    print(f"Verified {verify_complementary_square_residues()} forced complement residues over six radix depths.")
