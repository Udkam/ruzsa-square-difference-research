"""Finite checks for square-class matching in directly projected prime fibres."""

from itertools import combinations
from math import gcd, isqrt
from random import Random


def nonsquare(n):
    return isqrt(n)**2 != n


def transversal(p, rng):
    # The acceptance test enumerates actual physical differences.
    for _ in range(10000):
        table = [k + p * rng.randrange(2) for k in range(p)]
        present = set(table)
        pairs = [[(v, v+t) for v in table if v+t in present] for t in range(1, p)]
        if min(map(len, pairs))*8 >= p:
            break
    else:
        raise RuntimeError(f"no suitable transversal at {p}")
    for block in pairs:
        used = set()
        for a, b in block:
            if a not in used and b not in used:
                used.update((a, b))
        assert len(used)*12 >= p
    return table, pairs


def main():
    rng = Random(20261126)
    primes = [11, 13, 17, 19, 23, 29, 31, 37]
    J = 25**3
    residues = [sum(2 * 25**i for i in range(3) if mask >> i & 1)
                for mask in range(8)]
    high = [0, 2, 5]
    assert all(nonsquare(b-a) for a, b in combinations(high, 2))
    banks = {}
    whole = []
    for p, r in zip(primes, residues):
        table, pairs = transversal(p, rng)
        def point(e, v):
            return r + J * p * (v + p*e)
        physical = {point(e, v) for v in table for e in high}
        assert len(physical) == p*len(high)
        banks[p] = r, pairs
        whole.extend(physical)
    assert len(set(whole)) == len(whole)
    assert all(nonsquare(abs(a-b)) for a, b in combinations(whole, 2))

    seen = 0
    for m in range(2, 301):
        unit_squares = {j*j % m for j in range(m) if gcd(j, m) == 1}
        all_squares = {j*j % m for j in range(m)}
        for i, p in enumerate(primes):
            if gcd(m, p) > 1:
                continue
            t = next((q for q in primes[:i] if p*q % m in unit_squares), None)
            if t is None:
                continue
            r, pairs = banks[p]
            all_used = set()
            for e in high:
                for a, b in pairs[t-1]:
                    x, y = (r + J*p*(v+p*e) for v in (a, b))
                    if x in all_used or y in all_used:
                        continue
                    assert y-x == J*p*t and (y-x) % m in all_squares
                    all_used.update((x, y))
            assert len(all_used)*12 >= p*len(high)
            seen += 1
    print("physical points", len(whole), "moduli", 299, "certified matching banks", seen)


if __name__ == "__main__":
    main()
