"""Independent finite checks for signed residues, boxes, and the product of blocks."""

from itertools import combinations
from math import gcd, isqrt


def squares(modulus):
    return {r * r % modulus for r in range(modulus)}


def valid(block, modulus):
    residues = squares(modulus)
    return all(
        (s - t) % modulus not in residues
        for i, (b, s) in enumerate(block)
        for j, (c, t) in enumerate(block)
        if i != j and b >= c
    )


def check_prime_classes():
    total = 0
    for prime in (5, 7, 11, 13, 17, 19):
        residues = squares(prime)
        for q in range(1, 9):
            m = q**2
            if gcd(m, prime) != 1:
                continue
            for d in range(1, 81):
                if d % prime == 0:
                    continue
                for sign in (-1, 1):
                    for root in range(m):
                        if (root**2 + sign * d) % m:
                            continue
                        errors = [
                            ((root + m * j) ** 2 + sign * d) // m
                            for j in range(prime)
                        ]
                        assert any(e % prime not in residues for e in errors)
                        total += 1
    return total


def check_placements():
    total = 0
    for q in range(1, 5):
        m = q**2
        for (b, s), (c, t) in combinations(
            [(box, residue) for box in range(3) for residue in range(m)], 2
        ):
            if not valid(((b, s), (c, t)), m):
                continue
            for width in range(1, 14):
                for d in range(1 - width, width):
                    gap = abs(m * width * (b - c) + s - t + m * d)
                    assert gap and isqrt(gap)**2 != gap
                    total += 1
    return total


def check_products():
    blocks = []
    for q in (2, 3):
        m = q**2
        points = [(box, residue) for box in range(2) for residue in range(m)]
        for block in combinations(points, 2):
            if valid(block, m):
                blocks.append((m, block))
    total = 0
    for m, left in blocks:
        for n, right in blocks:
            result = [(2 * b + c, s + m * t) for b, s in left for c, t in right]
            assert len(set(s for _, s in result)) == 4
            assert valid(result, m * n)
            total += 1
    return total


if __name__ == "__main__":
    print("Prime/offset/root-class tests:", check_prime_classes())
    print("Physical signed-gap tests:", check_placements())
    print("Products of ranked blocks, including equal moduli:", check_products())
