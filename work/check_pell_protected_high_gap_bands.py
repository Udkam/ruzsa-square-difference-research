"""Verify Pell bands with exact integer interval endpoints and true output edges."""

from collections import Counter
from itertools import islice, product
from math import isqrt

from check_first_square_capacity_increment import clique_search
from check_record_middle_digit_roots import capacities_from_ends, points


def floor_surd(integer, radical_coefficient, radicand):
    return integer + isqrt(radical_coefficient ** 2 * radicand)


def bands(width, squareclass, root, pell_x, depth):
    radicand = squareclass * root ** 2
    assert pell_x ** 2 - radicand == 1
    assert radicand >= 8 * width
    constant, coefficient = 1, 0
    for _ in range(depth):
        constant, coefficient = (
            pell_x * constant + radicand * coefficient,
            constant + pell_x * coefficient,
        )
        lower = floor_surd(2 * width * constant, 2 * width * coefficient, radicand) // radicand + 1
        upper = floor_surd(constant, coefficient, radicand) // 3
        yield lower, upper


def square(value):
    return isqrt(value) ** 2 == value


if __name__ == "__main__":
    examples = (
        (5, 3, 4, 7, 3),
        (11, 2, 12, 17, 3),
        (16, 2, 12, 17, 3),
        (32, 2, 12, 17, 3),
        (22, 3, 15, 26, 3),
        (32, 3, 15, 26, 3),
        (8, 5, 4, 9, 3),
    )
    tested_bands = checked_offsets = positive_square_offsets = 0
    for width, squareclass, root, pell_x, depth in examples:
        for lower, upper in bands(width, squareclass, root, pell_x, depth):
            tested_bands += 1
            assert lower <= upper
            for t, offset in product(range(lower, upper + 1), range(1 - width, width)):
                gap = squareclass * (root * t) ** 2 + offset
                if square(gap):
                    assert offset > 0 and square(offset)
                    positive_square_offsets += 1
                checked_offsets += 1

    adjacency, cliques, extendable = clique_search(97)
    capacities = capacities_from_ends(97, adjacency, extendable)
    high = points(next(cliques((1 << 97) - 1, capacities[97])))
    tested_true_pairs = locally_square_pairs = 0
    for width, squareclass, root, pell_x, _ in examples:
        lower, upper = next(bands(width, squareclass, root, pell_x, 1))
        protected = {squareclass * t ** 2 for t in range(lower, upper + 1)}
        local_squares = {r ** 2 % root ** 2 for r in range(root ** 2)}
        high_pairs = Counter(bb - b for b, bb in product(high, repeat=2) if bb - b in protected)
        for mask in islice(cliques((1 << width) - 1, capacities[width]), 20):
            low = points(mask)
            for (h, count), a, aa in product(high_pairs.items(), low, low):
                gap = h * root ** 2 + aa - a
                assert not square(gap)
                tested_true_pairs += count
                if aa != a and (aa - a) % root ** 2 in local_squares:
                    locally_square_pairs += count

    assert positive_square_offsets > 0
    assert tested_true_pairs > locally_square_pairs > 0
    print("Bands, signed offsets, genuine positive-square offsets", tested_bands, checked_offsets, positive_square_offsets)
    print("True cross pairs in exact seeds, mixed pairs square modulo the slope", tested_true_pairs, locally_square_pairs)
