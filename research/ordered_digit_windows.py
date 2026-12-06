"""Check the four rank-window states for base-four words with digits 0,3."""

from fractions import Fraction as Q
from itertools import combinations
from math import isqrt


# State widths, the two order cuts, and the positive growth-test vector.
STATES = {
    "F": ((1, 1), (Q(1, 5), 1), 10000),
    "T": ((Q(1, 5), 1), (Q(1, 10), Q(1, 5)), 8801),
    "U": ((Q(1, 2), 1), (Q(1, 2), 0), 9605),
    "Y": ((1, Q(8, 9)), (Q(1, 5), 1), 9674),
}
CHILDREN = {"F": ("T", "F"), "T": ("U", "Y"),
            "U": ("F", "U"), "Y": ("T", "F")}


def power_lower(ratio, grid, exponent):
    """Compute the integer lower endpoint for a rational power."""
    num, den = exponent.numerator, exponent.denominator
    target = grid**den * ratio.numerator**num
    divisor = ratio.denominator**num
    lo, hi = 0, grid + 1
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if mid**den * divisor <= target:
            lo = mid
        else:
            hi = mid
    return lo


def certify_matrix(exponent, grid, vector):
    for name, ((a, b), (x, y), _) in STATES.items():
        windows = [(min(a, x), min(a, y)), (max(b-x, 0), max(b-y, 0))]
        total = 0
        for pair, child in zip(windows, CHILDREN[name]):
            if pair[1] == 0:
                # Discard the next fixed zero bit.
                factor = Q(pair[0], 4)
                assert child == "F"
            else:
                factor = Q(max(pair), 2)
                assert tuple(Q(w, 2) / factor for w in pair) == STATES[child][0]
            total += power_lower(factor, grid, exponent) * vector[child]
        margin = total - grid * vector[name]
        assert margin > 0
        print(f"{exponent} {name}: integer row margin {margin}")


def quotient_interval(start, end, bit):
    """Half-open interval of h for which 2*h+bit is in [start,end)."""
    return (start + 1-bit)//2, (end + 1-bit)//2


def construct(depth, start, length, name):
    """Return ranks, using exact integer windows and reflection at finite depth."""
    (a, b), (x, y), _ = STATES[name]
    assert 0 <= start and start+length <= 2**depth
    end0, end1 = start+int(a*length), start+int(b*length)
    if length < 32:
        return next(([r] for r in range(start, start+length)
                     if r < (end1 if r % 2 else end0)), [])
    cut_x, cut_y = start+int(x*length), start+int(y*length)
    result = []
    for bit, child in enumerate(CHILDREN[name]):
        if bit == 0:
            intervals = [quotient_interval(start, min(end0, cut), 0) for cut in (cut_x, cut_y)]
        else:
            # Before reflection the even tail uses cut_y and the odd tail cut_x.
            limit = 2**(depth-1)
            intervals = []
            for cut in (cut_x, cut_y):
                lo, hi = quotient_interval(min(cut, end1), end1, 1)
                intervals.append((limit-hi, limit-lo))
        (lo0, hi0), (lo1, hi1) = intervals
        assert lo0 == lo1
        if hi1 == lo1:
            assert child == "F"
            lo, hi = quotient_interval(lo0, hi0, 0)
            tails = [2*r for r in construct(depth-2, lo, hi-lo, child)]
        else:
            widths = STATES[child][0]
            size = min(int(Q(hi0-lo0)/widths[0]), int(Q(hi1-lo1)/widths[1]))
            tails = construct(depth-1, lo0, size, child)
        for tail in tails:
            high = 2**(depth-1)-1-tail if bit else tail
            rank = 2*high+bit
            assert start <= rank < (end1 if bit else end0)
            result.append(rank)
    return result


def as_integer(rank):
    value, place = 0, 1
    while rank:
        value += (rank % 2) * 3 * place
        place *= 4
        rank //= 2
    return value


def main():
    if not __debug__:
        raise RuntimeError("Run without -O or -OO to enable the certificate checks.")
    certify_matrix(Q(9, 16), 10**6, {name: row[2] for name, row in STATES.items()})
    certify_matrix(Q(1407, 2500), 10**9,
                   {"F": 1000000, "T": 880048, "U": 960543, "Y": 967374})
    for n in (8, 12, 16, 18):
        ranks = construct(n, 0, 2**n, "F")
        words = sorted(as_integer(r) for r in ranks)
        assert len(set(words)) == len(ranks)
        for x, y in combinations(words, 2):
            d = y-x
            assert isqrt(d)**2 != d
            # For this alphabet, the two-adic valuation of d is always even.
            assert (d // (d & -d)) % 8 != 1
        print(f"depth {n}: checked {len(words)} distinct codewords")


if __name__ == "__main__":
    main()
