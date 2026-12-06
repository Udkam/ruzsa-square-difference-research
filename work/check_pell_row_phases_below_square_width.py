"""Verify phase-retained Pell rows and mixed-class cycle discrepancies."""

from collections import Counter
from itertools import combinations, islice, product
from math import gcd, isqrt

from check_first_square_capacity_increment import clique_search
from check_record_middle_digit_roots import capacities_from_ends, points


def square(value):
    return isqrt(value) ** 2 == value


def square_free_set(points_to_check):
    return all(not square(high - low) for low, high in combinations(sorted(points_to_check), 2))


def phase_rows(low, high, width, high_width, minimum_gap, squareclass, pell_x, root):
    modulus = 2 * pell_x
    colors = (high_width + minimum_gap - 1) // minimum_gap
    assert pell_x ** 2 - squareclass * root ** 2 == 1 and root ** 2 >= 2 * width
    assert modulus <= width and 16 * colors <= modulus
    assert 8 * width * colors <= modulus * minimum_gap
    length = modulus // (8 * colors)
    residues = Counter(x % modulus for x in low)
    eligible = [
        sum(residues[(start + offset) % modulus] for offset in range(length))
        for start in range(modulus)
    ]
    start = max(range(modulus), key=eligible.__getitem__)
    retained = [x for x in low if (x - start) % modulus < length]
    assert len(retained) * 16 * colors >= len(low)

    sheared = {b: root ** 2 * b + b // squareclass for b in high}
    phased = {b: origin + (b // minimum_gap) * modulus // colors for b, origin in sheared.items()}
    images = [phased[b] + x for b, x in product(high, retained)]
    assert len(set(images)) == len(images)
    assert min(images) >= 0
    assert max(images) < (root ** 2 + 1) * high_width + width + modulus

    checked_pairs = old_square_pairs = 0
    for b, bb in combinations(high, 2):
        gap = bb - b
        if gap < minimum_gap or gap % squareclass or not square(gap // squareclass):
            continue
        for a, aa in product(retained, repeat=2):
            old_gap = sheared[bb] - sheared[b] + aa - a
            new_gap = phased[bb] - phased[b] + aa - a
            assert not square(new_gap)
            old_square_pairs += square(old_gap)
            checked_pairs += 1
    return checked_pairs, old_square_pairs, images


if __name__ == "__main__":
    adjacency, cliques, extendable = clique_search(97)
    capacities = capacities_from_ends(97, adjacency, extendable)
    cases = (
        (52, 65, 33, 2, 17, 12),
        (60, 67, 34, 2, 17, 12),
        (64, 69, 35, 2, 17, 12),
        (70, 83, 42, 3, 26, 15),
        (80, 80, 40, 3, 26, 15),
        (90, 95, 48, 3, 26, 15),
    )
    checked_layouts = checked_pairs = 0
    for width, high_width, *parameters in cases:
        low_masks = list(islice(cliques((1 << width) - 1, capacities[width]), 12))
        high_masks = list(islice(cliques((1 << high_width) - 1, capacities[high_width]), 12))
        for low, high in product(low_masks, high_masks):
            pairs, _, _ = phase_rows(points(low), points(high), width, high_width, *parameters)
            checked_pairs += pairs
            checked_layouts += 1
    assert checked_pairs > 0

    pairs, old_squares, images = phase_rows((0, 2179), (0, 242), 2450, 380, 212, 2, 99, 70)
    assert pairs == 4 and old_squares == 3 and len(images) == 4 and square_free_set(images)

    triangles = 0
    for modulus, left_index, right_index, dilation in product(range(2, 36), range(1, 12), range(1, 12), (1, 2, 7)):
        unit = modulus // gcd(modulus, 2)
        left_root, right_root = unit * left_index, unit * right_index
        small, middle, long = (dilation * left_root) ** 2, (4 * dilation * right_root) ** 2, (5 * dilation * left_root) ** 2
        discrepancy = long - small - middle
        assert discrepancy == 8 * (3 * left_root ** 2 - 2 * right_root ** 2) * dilation ** 2
        assert abs(discrepancy) >= 8 * (unit * dilation) ** 2
        triangles += 1
    print("Checked exact layouts, actual cross pairs, mixed-class triangles", checked_layouts, checked_pairs, triangles)
    print("Targeted phase fixture: original true edges, retained points", old_squares, len(images))
