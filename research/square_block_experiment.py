"""Measure square differences after repeating an extremal interval set as digits.

For each n, enumerate every largest square-difference-free B in [0,n), with
translations and reflections counted separately. For k = 2,3 use the smallest
square radix q >= n and form U = B + qB + ... + q^(k-1)B in [0,q^k).
Report the minimum and maximum edge counts over the extremizers, a minimizing B,
and ceil(v^2/(v+2E_min)), the independent-set lower bound for that example.
The two k values are optimized independently. This is a finite experiment.

Run: python research/square_block_experiment.py [n ...]
"""

import argparse
from math import isqrt


def extremizers(n: int) -> list[tuple[int, ...]]:
    """Enumerate maximum independent sets in the interval square-difference graph."""
    neighbors = [0] * n
    for x in range(n):
        for root in range(1, isqrt(n - 1 - x) + 1):
            neighbors[x] |= 1 << (x + root * root)

    best_size = 0
    best_sets = []
    chosen = []

    def extend(candidates: int) -> None:
        nonlocal best_size
        if not candidates:
            if len(chosen) > best_size:
                best_size = len(chosen)
                best_sets.clear()
            if len(chosen) == best_size:
                best_sets.append(tuple(chosen))
            return

        while candidates and len(chosen) + candidates.bit_count() >= best_size:
            bit = candidates & -candidates
            x = bit.bit_length() - 1
            candidates ^= bit
            chosen.append(x)
            extend(candidates & ~neighbors[x])
            chosen.pop()

    extend((1 << n) - 1)
    return best_sets


def edge_counts(digits: tuple[int, ...], radix: int) -> tuple[int, int]:
    words = [0]
    result = []
    for k in range(1, 4):
        words = [radix * word + digit for word in words for digit in digits]
        if k >= 2:
            # A bit at x and x+r^2 contributes one edge, counted at its lower end.
            occupied = sum(1 << x for x in words)
            largest_root = isqrt(words[-1] - words[0])
            edges = sum((occupied & (occupied >> (r * r))).bit_count()
                        for r in range(1, largest_root + 1))
            result.append(edges)
    return result[0], result[1]


def report(n: int) -> None:
    radix = (isqrt(n - 1) + 1) ** 2
    sets = extremizers(n)
    size = len(sets[0])
    measurements = [(edge_counts(digits, radix), digits) for digits in sets]
    for index, k in enumerate((2, 3)):
        minimum, witness = min((counts[index], digits) for counts, digits in measurements)
        maximum = max(counts[index] for counts, _ in measurements)
        vertices = size ** k
        denominator = vertices + 2 * minimum
        guaranteed = (vertices ** 2 + denominator - 1) // denominator
        print(n, radix, size, len(sets), k, vertices, minimum, maximum, guaranteed,
              ','.join(map(str, witness)), sep='\t')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('n', nargs='*', type=int, default=[8, 9, 15, 16, 24, 25, 36])
    args = parser.parse_args()
    if any(n < 1 for n in args.n):
        parser.error('n must be a positive integer')
    print('n\tq\tD(n)\t#optimal\tk\tvertices\tE_min\tE_max\tguaranteed\twitness')
    for n in args.n:
        report(n)
