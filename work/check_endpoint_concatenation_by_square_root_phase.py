"""Finite square-edge checks for endpoint arc cuts and a common three-slab mask."""

from fractions import Fraction
from itertools import combinations, islice, product
from math import isqrt
from random import Random

from check_first_square_capacity_increment import clique_search
from check_record_middle_digit_roots import capacities_from_ends, points


def square(value):
    return isqrt(value) ** 2 == value


def root_offsets(gap, span, center):
    smallest = gap - span + 1
    largest = gap + span - 1
    roots = range(isqrt(smallest - 1) + 1, isqrt(largest) + 1)
    return {root - center for root in roots}


def arc_filter(left, right, center, margin, *, modulus=None):
    if modulus is None:
        modulus = 2 * center
    shift = center ** 2
    raw = 0
    best = None
    for start, length in product(range(modulus), range(1, modulus)):
        origin = 2 * start + 1
        span = 2 * length
        first = [value for value in left if 2 * margin < (2 * value - origin) % (2 * modulus) < span - 2 * margin]
        second = [value for value in right
                  if span + 2 * margin < (2 * (value - shift) - origin) % (2 * modulus) < 2 * modulus - 2 * margin]
        score = min(len(first) * len(right), len(second) * len(left))
        if score > raw:
            raw = score
            best = first, second
    assert best is not None
    return best


def add_pins(left, right, left_pins, right_pins):
    assert all(not square(y - x) for x, y in product(left_pins, right_pins))
    kept_left = {x for x in left if all(not square(y - x) for y in right_pins)} | set(left_pins)
    kept_right = {y for y in right if all(not square(y - x) for x in left_pins)} | set(right_pins)
    return kept_left, kept_right


def common_mask(profiles, modulus, margin):
    random = Random(20261205)
    length = Fraction(modulus, 3)
    assert margin <= length / 8
    for _ in range(10000):
        boundaries = [
            length * index + length * Fraction(random.randint(-15, 15), 60)
            for index in range(3)
        ]
        colors = [random.randrange(3) for _ in boundaries]
        kept = []
        for index, family in enumerate(profiles):
            selected = []
            for profile in family:
                survivors = []
                for value in profile:
                    residue = (value - boundaries[0]) % modulus + boundaries[0]
                    for piece, start in enumerate(boundaries):
                        end = boundaries[piece + 1] if piece < 2 else boundaries[0] + modulus
                        if colors[piece] == index and start + margin < residue < end - margin:
                            survivors.append(value)
                selected.append(survivors)
            kept.append(selected)
        if min(len(profile) for family in kept for profile in family) >= 2:
            return kept
    raise AssertionError("No finite fixture mask found")


if __name__ == "__main__":
    width = 73
    adjacency, cliques, extendable = clique_search(width)
    capacities = capacities_from_ends(width, adjacency, extendable)
    assert capacities[width] == capacities[width - 1] + 1
    exact = [points(mask) for mask in islice(cliques((1 << width) - 1, capacities[width]), 6)]

    gap = 1026
    center = isqrt(gap)
    offsets = root_offsets(gap, width, center)
    assert len(offsets) == 3
    margin = max(k * k for k in offsets)
    paired_layouts = paired_cross_edges = small_half = 0
    for left, relative_right in product(exact, repeat=2):
        right = [gap + value for value in relative_right]
        paired_cross_edges += sum(square(y - x) for x, y in product(left, right))
        first, second = arc_filter(left, right, center, margin)
        small_half = max(small_half, len(left) // 2 - min(len(first), len(second)))
        first, second = add_pins(first, second, (0, width - 1), (gap, gap + width - 1))
        assert all(not square(y - x) for x, y in product(first, second))
        paired_layouts += 1
    assert paired_cross_edges > 0

    modulus = 24
    origins = [0, 36 ** 2, 60 ** 2]
    assert {
        k * k for i, j in combinations(range(3), 2)
        for k in root_offsets(origins[j] - origins[i], width, isqrt(origins[j] - origins[i]))
    } == {0, 1}
    kept = common_mask([exact[:2], exact[2:4], exact[4:6]], modulus, 1)
    tested_joint_choices = 0
    for templates in product(*kept):
        for i, j in combinations(range(3), 2):
            assert all(not square(origins[j] + y - origins[i] - x) for x, y in product(templates[i], templates[j]))
        tested_joint_choices += 1
    print("Exact two-slab layouts, original square edges, worst half-retention gap", paired_layouts, paired_cross_edges, small_half)
    print("Common-mask profile sizes, joint choices verified", [[len(s) for s in family] for family in kept], tested_joint_choices)
