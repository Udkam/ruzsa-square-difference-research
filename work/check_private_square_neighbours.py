"""Finite checks of the ternary routing and the actual disjoint square neighbours."""

from collections import Counter
from itertools import combinations
from math import isqrt


def square(n):
    return n >= 0 and isqrt(n) ** 2 == n


def route(y, d):
    for j in range(d):
        q = 9 ** j
        digit = y // q % 3
        if digit == 1:
            return j, j, 9 * q, y % q
        if digit == 0:
            return j, j + 1, 81 * q, y % q + 2 * q
    q = 9 ** d
    return d, d + 1, q, y % q


def square_edge(a, b):
    return square(abs(a - b))


def local_route_checks():
    cases = 0
    for d in (1, 2, 3):
        for y in range(9 ** d):
            j, level, modulus, residue = route(y, d)
            if j < d:
                assert (y - residue) % (9 ** j) == 0
                unit = (y - residue) // (9 ** j)
                assert unit % 3 == 1
                base = modulus // (9 ** j)
                for suffix in range(9):
                    target = unit - suffix * base
                    assert any((r * r - target) % (9 * base) == 0
                               for r in range(9 * base))
            else:
                assert level == d + 1 and residue == y
            cases += 1
    return cases


def actual_witness(length, width, band, guards):
    d = 0
    while 9 ** d < width:
        d += 1
    begin, end = length - 3 * band // 4, length - band // 2
    cuts = [begin + (end - begin) * j // (d + 2) for j in range(d + 3)]
    previous = []
    private = {}
    routes = {y: route(y, d) for y in range(length, length + width)}
    for y in sorted(routes, key=lambda z: -routes[z][0]):
        j, level, modulus, residue = routes[y]
        lo = 1 + isqrt(y - cuts[level + 1])
        hi = isqrt(y - cuts[level])
        picked = []
        valid_residues = [r for r in range(modulus)
                          if (y - r ** 2) % modulus == residue]
        for rem in valid_residues:
            r = lo + (rem - lo) % modulus
            while r <= hi and len(picked) < guards:
                x = y - r * r
                if x % 7 in (3, 5, 6) and not any(square_edge(a, x) for a in previous):
                    picked.append(x)
                    previous.append(x)
                r += modulus
            if len(picked) == guards:
                break
        assert len(picked) == guards, (y, j, level)
        private[y] = picked
    assert len(set(previous)) == guards * width
    assert all(not square_edge(a, b) for a, b in combinations(previous, 2))
    for y, donors in private.items():
        assert all(0 <= a < length and square(y - a) for a in donors)
    assert all(0 < (a % 7) and a % 7 not in {1, 2, 4} for a in previous)
    return Counter(j for j, _, _, _ in routes.values())


if __name__ == "__main__":
    print("verified ternary addresses and all nine further root lifts:",
          local_route_checks())
    for length, width, band, k in (
        (10 ** 13 + 31, 68, 10 ** 12, 4),
        (10 ** 15 + 37, 95, 10 ** 14, 6),
        (10 ** 15 + 89, 133, 10 ** 14, 7),
    ):
        counts = actual_witness(length, width, band, k)
        print(f"L={length}, H={width}, k={k}, distinct donors={width*k}, "
              f"depths={dict(sorted(counts.items()))}")
