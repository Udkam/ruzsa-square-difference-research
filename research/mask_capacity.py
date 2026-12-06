"""Exact finite windows and modular certificates for position-dependent low digits.

Run python research/mask_capacity.py --radix 9 --digits 0 7 --widths 1 2 4 8 16
The finite-window and periodic rows bound the asymptotic mean from opposite sides.
The search is exponential in the number of allowed digit-position pairs.
"""

import argparse
from fractions import Fraction
from math import isqrt


def conflicts(radix, locations, first, second, square_residues):
    b, u = first
    c, v = second
    if b == c:
        return False
    delta = abs(b + radix * u - c - radix * v)
    if square_residues is not None:
        modulus = radix * locations
        return delta % modulus in square_residues or (-delta) % modulus in square_residues
    gap = abs(u - v)
    return (gap == 0 or isqrt(gap) ** 2 != gap) and isqrt(delta) ** 2 == delta


def optimum(radix, digits, locations, periodic=False):
    vertices = [(b, u) for u in range(locations) for b in digits]
    modulus = radix * locations
    residues = {k * k % modulus for k in range(modulus)} if periodic else None
    compatible = [0] * len(vertices)
    for j, right in enumerate(vertices):
        for i in range(j):
            if not conflicts(radix, locations, vertices[i], right, residues):
                compatible[i] |= 1 << j
                compatible[j] |= 1 << i

    # Each colour class is a clique in the conflict graph, so an independent
    # set can use at most one member of each class.
    def colour_order(candidates):
        order = []
        colour = 0
        while candidates:
            colour += 1
            this_class = candidates
            while this_class:
                bit = this_class & -this_class
                i = bit.bit_length() - 1
                order.append((i, colour))
                candidates ^= bit
                this_class &= ~bit & ~compatible[i]
        return order

    best = ()

    def extend(candidates, chosen):
        nonlocal best
        if len(chosen) > len(best):
            best = chosen
        for i, bound in reversed(colour_order(candidates)):
            if len(chosen) + bound <= len(best):
                break
            extend(candidates & compatible[i], chosen + (i,))
            candidates &= ~(1 << i)

    extend((1 << len(vertices)) - 1, ())
    witness = [vertices[i] for i in best]
    assert all(not conflicts(radix, locations, left, right, residues)
               for i, right in enumerate(witness) for left in witness[:i])
    return witness


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--radix", type=int, default=9)
    parser.add_argument("--digits", nargs="+", type=int, default=[0, 7])
    parser.add_argument("--widths", nargs="+", type=int, default=[1, 2, 4, 8, 16])
    parser.add_argument("--periods", nargs="+", type=int, default=[1, 2, 4])
    args = parser.parse_args()
    if args.radix < 4 or isqrt(args.radix)**2 != args.radix:
        parser.error("radix must be a square of an integer at least two")
    if len(set(args.digits)) != len(args.digits) or not all(0 <= b < args.radix for b in args.digits):
        parser.error("digits must be distinct integers in the radix interval")
    if min(args.widths + args.periods) < 1:
        parser.error("widths and periods must be positive")
    print("model\tlength\tmaximum count\tmean")
    for periodic, lengths in [(False, args.widths), (True, args.periods)]:
        for length in lengths:
            size = len(optimum(args.radix, args.digits, length, periodic))
            print("periodic" if periodic else "finite", length, size, Fraction(size, length), sep="\t")
