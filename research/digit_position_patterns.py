"""Certify position-density bounds for the 84 extremal alphabets in base 36.

Run python -B research/digit_position_patterns.py.  Uses only the standard
library and the adjacent exhaustive interval-extremizer enumeration.

If an alphabet supports a displayed signed digit difference at every indicated
position, the two corresponding words differ by the displayed square. Shifting
all positions preserves this obstruction because 36 is a square. The local
upper bounds below count all binary occupancy masks in a single interval.
Matching periodic patterns certify only the relaxation to the listed forbidden
patterns. The modular lower bounds apply to the actual integer words.
"""

from collections import Counter
from functools import cache
from math import isqrt

from square_block_experiment import extremizers


BASE = 36
ADJACENT = (0, 1)
GAP_TWO = (0, 2)
EVEN_THREE = (0, 2, 4)
MIXED_FOUR = (0, 2, 5, 7)
EVEN_SEVEN = tuple(range(0, 13, 2))

# Each triple is (positions, signed differences in order, square root).
CERTIFICATES = (
    (GAP_TWO, (-32, 6), 88),
    (EVEN_THREE, (-32, 2, 31), 7216),
    (MIXED_FOUR, (-32, -30, -10, 13), 1009024),
    (EVEN_SEVEN, (-32, -10, -7, -29, -14, 34, 24), 10669837016),
)


@cache
def squares_mod(gap):
    modulus = BASE**gap
    return {r * r % modulus for r in range(modulus)}


def separated(differences, gap):
    """The first occupied differing digit precludes a square modulo 36^gap."""
    modulus = BASE**gap
    return all(d % modulus not in squares_mod(gap) for d in differences if d)


def adjacent_witness(differences):
    """For a positive highest difference, check all possible integer roots."""
    diameter = max(differences)
    for high in sorted(d for d in differences if d > 0):
        mid = BASE * high
        for root in range(isqrt(mid - diameter - 1) + 1, isqrt(mid + diameter) + 1):
            low = root * root - mid
            if low and low in differences:
                return low, high, root
    raise AssertionError("missing adjacent-position obstruction")


@cache
def certify_block(width, forbidden, periodic):
    """Compute the maximal occupancy of a width-window and check a local maximizer."""
    translated_masks = []
    for positions in forbidden:
        mask = sum(1 << i for i in positions)
        translated_masks.extend(mask << s for s in range(width - positions[-1]))
    best = max(mask.bit_count() for mask in range(1 << width)
               if all(mask & bad != bad for bad in translated_masks))
    included = set(periodic)
    assert best == len(included)
    assert all(any((s + i) % width not in included for i in positions)
               for s in range(width) for positions in forbidden)
    return f"{best}/{width}"


def report():
    for positions, coefficients, root in CERTIFICATES:
        assert len(positions) == len(coefficients)
        assert sum(d * BASE**i for d, i in zip(coefficients, positions)) == root**2

    alphabets = extremizers(BASE)
    assert len(alphabets) == 84 and all(len(b) == 11 for b in alphabets)
    totals = Counter()
    representatives = {}
    for alphabet in alphabets:
        diffs = {x - y for x in alphabet for y in alphabet}
        adjacent_witness(diffs)
        active = {p for p, coeffs, _ in CERTIFICATES if all(d in diffs for d in coeffs)}
        if separated(diffs, 2):
            group, forbidden, width, periodic = "2", (ADJACENT,), 2, (0,)
        elif separated(diffs, 3):
            group = "3"
            if EVEN_THREE in active:
                forbidden, width, periodic = (ADJACENT, EVEN_THREE), 5, (0, 2)
            elif {MIXED_FOUR, EVEN_SEVEN} <= active:
                forbidden = (ADJACENT, MIXED_FOUR, EVEN_SEVEN)
                width, periodic = 16, (0, 2, 4, 6, 8, 10, 13)
            else:
                assert EVEN_SEVEN in active
                forbidden, width, periodic = (ADJACENT, EVEN_SEVEN), 13, (0, 2, 4, 6, 8, 10)
        else:
            # -23 is 1 modulo 8 and 1 modulo 3, hence a square modulo
            # every power of 2 and of 3. No higher power of 36 separates B.
            assert -23 in diffs and GAP_TWO in active
            group, forbidden, width, periodic = "none", (ADJACENT, GAP_TWO), 3, (0,)
        bound = certify_block(width, forbidden, periodic)
        key = group, bound
        totals[key] += 1
        representatives.setdefault(key, alphabet)

    print("true-square certificates (positions, coefficients, root)")
    for witness in CERTIFICATES:
        print(*witness)
    print("separating_gap\tposition_density_upper\talphabets\trepresentative")
    for key, count in totals.items():
        print(*key, count, representatives[key], sep="\t")
    print("Actual lower bounds: 1/2 for separating gap 2, 1/3 for gap 3.")


if __name__ == "__main__":
    report()
