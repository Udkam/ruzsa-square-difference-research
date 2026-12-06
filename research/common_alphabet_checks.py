"""Exact finite checks for common-alphabet-amplification.md (standard library only)."""

from collections import Counter
from itertools import combinations
from math import isqrt
from statistics import median


def is_square(value):
    return value >= 0 and isqrt(value) ** 2 == value


def avoids_squares(points):
    return all(not is_square(b - a) for a, b in combinations(sorted(points), 2))


def gap_triples(n, alphabet, high, radix):
    """List each (positive high gap, upper-row digit, lower-row digit) once."""
    assert radix >= n and min(alphabet) >= 0 and max(alphabet) < n
    gaps = {v - u for u, v in combinations(sorted(high), 2)}
    for gap in sorted(gaps):
        center = radix * gap
        first = isqrt(center - n) + 1
        last = isqrt(center + n - 1)
        for r in range(first, last + 1):
            delta = r * r - center
            for a in sorted(alphabet):
                b = a - delta
                if b in alphabet:
                    yield gap, a, b


def check_by_pairs(n, alphabet, high):
    """Enumerate actual row pairs independently, including equal low digits."""
    saw_loop = saw_repeated_gap = False
    for radix in range(n, 2 * n):
        triples = list(gap_triples(n, alphabet, high, radix))
        actual = Counter()
        for u, v in combinations(sorted(high), 2):
            for a in alphabet:
                for b in alphabet:
                    if is_square((radix * v + a) - (radix * u + b)):
                        actual[v - u, a, b] += 1
        assert len(triples) == len(set(triples)) and set(triples) == set(actual)
        saw_loop |= any(a == b for _, a, b in triples)
        saw_repeated_gap |= any(count > 1 for count in actual.values())
        retained = alphabet - {a for _, a, _ in triples}
        union = {radix * v + a for v in high for a in retained}
        assert len(union) == len(high) * len(retained) and avoids_squares(union)
    assert saw_loop and saw_repeated_gap


def check_root_bound():
    for t in range(1, 81):
        factors = [p for p in range(2, t + 1) if t % p == 0
                   and all(p % j for j in range(2, isqrt(p) + 1))]
        roots = Counter(z*z % t for z in range(t))
        for d in range(-2*t, 2*t + 1):
            divisor_sum = sum(w for w in range(1, isqrt(t) + 1)
                              if t % (w*w) == 0 and d % (w*w) == 0)
            assert roots[d % t] <= 2 ** (1 + len(factors)) * divisor_sum


def example():
    digits = {0, 2, 5, 7, 10, 12, 15, 17, 20, 22}
    alphabet = {a + 25*b for a in digits for b in digits}
    n, high = 625, {0, 43, 86, 129}
    assert avoids_squares(alphabet) and avoids_squares(high)
    sizes = []
    for radix in range(n, 2*n):
        removed = {a for _, a, _ in gap_triples(n, alphabet, high, radix)}
        sizes.append(len(alphabet - removed))
    best = n + sizes.index(max(sizes))
    retained = alphabet - {a for _, a, _ in gap_triples(n, alphabet, high, best)}
    union = {best*v + a for a in retained for v in high}
    assert max(union) < n*n and len(union) == len(high)*len(retained)
    assert avoids_squares(union)
    print(f"n={n}, original={len(alphabet)}, high={sorted(high)}, radices={len(sizes)}")
    print(f"retained min/median/max={min(sizes)}/{median(sizes)}/{max(sizes)}")
    print(f"first best radix={best}, union size={len(union)}, span={max(union)-min(union)}")
    print(f"radices retaining all digits={sizes.count(len(alphabet))}")


if __name__ == "__main__":
    check_by_pairs(10, {0, 2, 5, 8}, {0, 3, 6})
    check_root_bound()
    example()
