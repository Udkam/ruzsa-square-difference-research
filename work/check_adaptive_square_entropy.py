"""Optimize completed congruence protocols on exact interval maximizers."""

from fractions import Fraction
from functools import cache
from itertools import product
from math import isqrt, prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "research"))
from square_block_experiment import extremizers


def split(length, points, root):
    period = root**2
    by_residue = {}
    for x in points:
        high, low = divmod(x, period)
        by_residue.setdefault(low, []).append(high)
    return [(1+(length-1-r)//period, tuple(b)) for r, b in by_residue.items()]


def solve(length, points, low, high, u=3, v=4, schedule=None):
    def score(n, b):
        return Fraction(len(b)**v, n**u)**len(b)

    @cache
    def best(n, b, depth):
        best_value, action = (score(n, b), 0) if low <= n <= high else (0, -1)
        for p in range(2, isqrt((n-1)//(low-1))+1):
            if schedule is not None and (depth >= len(schedule) or p != schedule[depth]):
                continue
            if any(p % d == 0 for d in range(2, isqrt(p)+1)):
                continue
            parts = split(n, b, p)
            value = prod(best(nn, bb, depth+1)[0] for nn, bb in parts)
            if value > best_value:
                best_value, action = value, p
        return best_value, action

    def leaves(n, b, depth=0):
        action = best(n, b, depth)[1]
        if action == 0:
            return [(n, len(b))]
        assert action >= 2
        return [item for nn, bb in split(n, b, action) for item in leaves(nn, bb, depth+1)]

    single_value, single_root = 0, 0
    for q in range(2, isqrt((length-1)//(low-1))+1):
        parts = split(length, points, q)
        if all(low <= n <= high for n, _ in parts):
            value = prod(score(n, b) for n, b in parts)
            if value > single_value:
                single_value, single_root = value, q
    optimal, first_prime = best(length, points, 0)
    return score(length, points), single_value, optimal, single_root, first_prime, (
        leaves(length, points) if optimal else []
    )


def classify(n, low, high):
    sets = sorted(extremizers(n))
    rows = []
    for i, b in enumerate(sets, 1):
        base, fixed, adaptive, q, p, leaves = solve(n, b, low, high)
        rows.append((i, fixed >= base, adaptive >= base, adaptive > fixed, q, p, leaves))
    return rows


def witness_ratio_power(n, points, weights, low, high):
    """Return the fortieth power of the dual comparison when |points|=10, s=3/4."""
    count = len(points)
    assert len(weights) == count and all(v > 0 for v in weights)
    ratios = []
    for q in range(2, isqrt((n-1)//(low-1))+1):
        for residue in {x % q**2 for x in points}:
            length = 1+(n-1-residue)//q**2
            if low <= length <= high:
                total = sum(v for x, v in zip(points, weights) if x % q**2 == residue)
                ratios.append(Fraction(n, length)**(3*count)
                              * Fraction(total, count)**(4*count) / prod(weights)**4)
    return max(ratios)


def main():
    peaks = sorted(extremizers(34))
    rows = classify(34, 2, 10)
    assert len(rows) == 308 and all(len(a) == 10 for a in peaks)
    assert not any(r[1] for r in rows)
    assert [r[0] for r in rows if r[2]] == [37, 138]
    assert sorted(rows[36][-1]) == [(2, 1), (3, 1), (8, 4), (9, 4)]
    print("I34: 308 maximizers, 0 uniform-modulus passes, 2 adaptive passes")
    a = peaks[19]
    assert a == (0, 2, 5, 10, 12, 15, 17, 22, 29, 32)
    equal = witness_ratio_power(34, a, (1,)*10, 2, 10)
    weighted = witness_ratio_power(34, a, tuple(2 if x in (0, 2, 32) else 3 for x in a), 2, 10)
    assert equal > Fraction(123, 100)**40
    assert weighted < Fraction(94551, 100000)**40
    print("I34 #20 weighted ratio:", float(weighted)**(1/40))
    peaks56 = sorted(extremizers(56))
    rows56 = classify(56, 2, 15)
    assert len(rows56) == 226 and len(peaks56[14]) == 15
    assert not any(r[1] for r in rows56) and sum(r[2] for r in rows56) == 18
    a = peaks56[14]
    base, _, adaptive, _, p, leaves = solve(56, a, 2, 15)
    assert p == 2 and adaptive > base
    assert sorted(leaves) == [(2, 1)]*3 + [(3, 2)]*3 + [(4, 2)]*3
    # No admissible branch can make three proper queries: 4^3>56-1.
    scheduled = max(solve(56, a, 2, 15, schedule=order)[2]
                    for order in product((2, 3, 5, 7), repeat=2))
    assert scheduled < base
    print("I56: 226 maximizers, 0 uniform-modulus passes, 18 adaptive passes")
    print("I56 #15 score ratios: best fixed schedule", float(scheduled/base),
          "adaptive", float(adaptive/base))


if __name__ == "__main__":
    main()
