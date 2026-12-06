"""Finite checks for complete-nonsquare-differences.md. Python standard library."""

from itertools import product
from math import isqrt, lcm


def square(value):
    return value >= 0 and isqrt(value) ** 2 == value


def check_residue_pairs():
    comparisons = 0
    for width in range(2, 16):
        for a, b in product(range(2, 13), repeat=2):
            if lcm(a, b) < width:
                continue
            for sign in (-1, 1):
                lines = {}
                for x, y in product(range(width), repeat=2):
                    key = y + sign * x
                    lines.setdefault(key, []).append((x % a, y % b))
                for key, residues in lines.items():
                    length = width - abs(key if sign == -1 else key - width + 1)
                    assert len(set(residues)) == len(residues) == length
                    comparisons += 1
    return comparisons


def check_endpoint_protection():
    checked = 0
    for width in range(3, 13):
        for n in range(3 * width, 7 * width + 1):
            possible_squares = [
                r * r for r in range(isqrt(n) + 1) if n - 2 * width <= r * r <= n
            ]
            for d in range(n - width, n - width // 2):
                if square(d):
                    continue
                for modulus in range(2, 16):
                    if any((sq - d) % modulus == 0 for sq in possible_squares):
                        continue
                    for x in range(n - d):
                        y = x + d
                        right = range(n - width + (y - (n - width)) % modulus, n, modulus)
                        left = range(x % modulus, width, modulus)
                        assert all(not square(z - x) for z in right)
                        assert all(not square(y - z) for z in left)
                        checked += 1
    return checked


def check_carry():
    for u in range(1, 200001):
        root = isqrt(u)
        if u % 4 == 0:
            r = root if root % 2 else root - 1
        elif u % 4 == 1:
            r = root + 1 + (root + 1) % 2
        elif u % 4 == 2:
            r = max(2, root - root % 2)
        else:
            r = root
        d = abs(r * r - u)
        assert r > 0 and d % 4 in (2, 3) and d <= 4 * root + 4
    return 200000


def small_extremizers(n):
    neighbors = [
        sum(1 << j for j in range(i + 1, n) if not square(j - i))
        for i in range(n)
    ]
    best = 0
    winners = []

    def extend(chosen, candidates):
        nonlocal best, winners
        if len(chosen) > best:
            best, winners = len(chosen), []
        if len(chosen) == best:
            winners.append(chosen)
        while candidates and len(chosen) + candidates.bit_count() >= best:
            first = candidates & -candidates
            index = first.bit_length() - 1
            candidates ^= first
            extend(chosen + (index,), candidates & neighbors[index])

    extend((), (1 << n) - 1)
    return best, winners


if __name__ == "__main__":
    print("Residue-pair cardinalities:", check_residue_pairs())
    print("Protected endpoint checks:", check_endpoint_protection())
    print("Signed square-carry checks:", check_carry())
    best, winners = small_extremizers(22)
    missing = set.intersection(*[
        {d for d in range(1, 22) if not square(d)} - {x - y for x in row for y in row}
        for row in winners
    ])
    assert best == 9 and len(winners) == 4
    print("D(22), number of exact maximizers, nonsquares missing in all:",
          best, len(winners), sorted(missing))
