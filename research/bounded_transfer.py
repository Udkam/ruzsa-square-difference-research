"""Exact finite-width transfer tests for U -> B + P*U, with square radix P.

For a square-difference-free B in [0,n), find the first nonsquare high gap t
for which Pt+b-b' is a square. A finite t is exactly the maximum guaranteed
width M, since gaps in [0,M) are at most M-1. If B fails modular independence
at a square radix P, SquareBlocks.lean gives a witness 1 <= t < P.

Run: python research/bounded_transfer.py [n ...] [--base-offsets 0 1]
     [--widths 4 8] [--all] [--check]
"""

import argparse
from itertools import combinations
from math import isqrt

from square_block_experiment import extremizers


def is_square(n: int) -> bool:
    return isqrt(n) ** 2 == n


def gap_obstructions(n: int, radix: int) -> dict[int, tuple[int, int, int]]:
    """Map positive digit distances to their first (high gap, signed delta, root)."""
    first = {}
    for t in range(1, radix):
        if is_square(t):
            continue
        center = radix * t
        for r in range(isqrt(center - n) + 1, isqrt(center + n - 1) + 1):
            delta = r * r - center
            if delta:
                first.setdefault(abs(delta), (t, delta, r))
    residues = {r * r % radix for r in range(radix)}
    for d in range(1, n):
        if not is_square(d):
            assert (d in first) == (d % radix in residues or (-d) % radix in residues)
    return first


def first_failure(digits, first):
    """Return the earliest (t,b,b',r) with Pt+b-b'=r², or None."""
    failures = []
    for lo, hi in combinations(digits, 2):
        obstruction = first.get(hi - lo)
        if obstruction is not None:
            t, delta, r = obstruction
            b, other = (hi, lo) if delta > 0 else (lo, hi)
            failures.append((t, b, other, r))
    return min(failures, default=None)


def best_at_width(n: int, width: int, first) -> tuple[int, ...]:
    """Find one largest B for this width. The forbidden distances include t=0."""
    forbidden = {d for d in range(1, n) if is_square(d)}
    forbidden.update(d for d, (t, _, _) in first.items() if t < width)
    neighbors = [sum(1 << (x + d) for d in forbidden if x + d < n) for x in range(n)]
    best = ()

    def extend(chosen: tuple[int, ...], candidates: int) -> None:
        nonlocal best
        if len(chosen) > len(best):
            best = chosen
        while candidates and len(chosen) + candidates.bit_count() > len(best):
            bit = candidates & -candidates
            x = bit.bit_length() - 1
            candidates ^= bit
            extend(chosen + (x,), candidates & ~neighbors[x])

    extend((), (1 << n) - 1)
    return best


def check_small_cases() -> None:
    """Check exact widths and low-set optima using literal high-set enumeration."""
    def free(points):
        return all(not is_square(abs(y - x)) for x, y in combinations(points, 2))

    def free_subsets(n):
        return [s for k in range(n + 1) for s in combinations(range(n), k) if free(s)]

    for n in range(1, 7):
        radix = (isqrt(n - 1) + 1) ** 2
        first = gap_obstructions(n, radix)
        lows = free_subsets(n)
        for width in range(1, radix + 1):
            highs = free_subsets(width)
            maximum = 0
            for digits in lows:
                direct = all(free([radix*u + b for u in high for b in digits]) for high in highs)
                fail = first_failure(digits, first)
                assert direct == (fail is None or width <= fail[0]), (digits, width, radix)
                if direct:
                    maximum = max(maximum, len(digits))
            assert maximum == len(best_at_width(n, width, first))


def display(seq) -> str:
    return ','.join(map(str, seq))


def report(n, offset, sets, widths, show_all):
    radix = (isqrt(n - 1) + 1 + offset) ** 2
    first = gap_obstructions(n, radix)
    histogram = {}
    best_width = 0
    best = ()
    witness = None
    for digits in sets:
        failure = first_failure(digits, first)
        width = float('inf') if failure is None else failure[0]
        histogram[width] = histogram.get(width, 0) + 1
        if width > best_width:
            best_width, best, witness = width, digits, failure
        if show_all:
            print('low', n, radix, width, display(digits), display(failure or ()), sep='\t')
    distribution = ','.join(f'{w}:{histogram[w]}' for w in sorted(histogram))
    print('optimal', n, radix, len(best), len(sets), best_width, distribution,
          display(best), display(witness or ()), sep='\t')
    for width in widths:
        chosen = best_at_width(n, width, first)
        print('width', n, radix, width, len(chosen), display(chosen), sep='\t')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('n', nargs='*', type=int, default=[8, 9, 16, 18, 23, 25, 36])
    parser.add_argument('--base-offsets', nargs='+', type=int, default=[0])
    parser.add_argument('--widths', nargs='+', type=int, default=[4, 8])
    parser.add_argument('--all', action='store_true', help='also print every extremal low set')
    parser.add_argument('--check', action='store_true', help='cross-check all low and high subsets at small scales')
    args = parser.parse_args()
    if min(args.n) < 1 or min(args.widths) < 1 or min(args.base_offsets) < 0:
        parser.error('n and widths must be positive and root offsets nonnegative')
    if args.check:
        check_small_cases()
        print('PASS: literal low/high subset check for n=1..6 and 1<=M<=P')
    print('optimal\tn\tP\tD(n)\t#optimal\tbest M\tM:count\tbest B\tfailure(t,b,b\',r)')
    print('width\tn\tP\tM\tmax |B|\twitness B')
    for n in args.n:
        sets = extremizers(n)
        for offset in args.base_offsets:
            report(n, offset, sets, args.widths, args.all)
