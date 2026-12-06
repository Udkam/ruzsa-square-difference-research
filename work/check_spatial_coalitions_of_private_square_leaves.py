"""Check interior private leaves, localized old blockers, and block sampling."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, islice, product
from math import isqrt

from check_disjoint_square_stars import choose_menu, extract, square
from check_first_square_capacity_increment import clique_search
from check_record_middle_digit_roots import capacities_from_ends, points


def verify_coalition(host, leaves, neighbors, coalition, start, length, width, capacities):
    if not coalition:
        return 0, 0
    captured = {leaf for owner in coalition for leaf in leaves[owner] if neighbors[leaf] <= coalition}
    assert all(neighbors[leaf] for leaf in captured)
    checked = 0
    for degree in (2, 3, 4):
        radius = ((length - 1) // (2 * (degree - 1))) ** 2
        left, right = max(0, start - radius), min(width, start + length + radius)
        high = {leaf for leaf in captured if len(neighbors[leaf]) >= degree}
        assert all(left <= leaf < right for leaf in high)
        region = right - left
        assert len(high) * capacities[region] <= (2 * region - 1) * len(coalition)
        checked += bool(high)
    unique = {leaf for leaf in captured if len(neighbors[leaf]) == 1}
    for owner in coalition:
        group = leaves[owner] & unique
        assert all(square(a - b) for a, b in combinations(group, 2))
    assert coalition <= set(host)
    return len(captured), checked


def check_random_block_formula(host, leaves, neighbors, length, exhaustive):
    blocks = {point // length for point in host}
    exposure = {leaf: {point // length for point in neighbors[leaf]} for group in leaves.values() for leaf in group}
    expectation = sum(Fraction(1, 2 ** len(needed)) for needed in exposure.values())
    single = sum(len(needed) == 1 for needed in exposure.values())
    assert expectation <= Fraction(single, 2) + Fraction(len(exposure) - single, 4)
    if exhaustive and len(blocks) <= 9:
        total = count = 0
        for bits in product((0, 1), repeat=len(blocks)):
            selected = {block for block, bit in zip(sorted(blocks), bits) if bit}
            total += sum(needed <= selected for needed in exposure.values())
            count += 1
        assert Fraction(total, count) == expectation
        return True
    return False


def check_host(host, width, horizon, size, capacities):
    shifts = tuple(2 * s * s for s in range(1, isqrt(horizon // 2) + 1))
    (repeated, collisions, multiplicities), menu = choose_menu(host, shifts, size)
    records = Counter()
    for reverse in (False, True):
        _, _, _, full = extract(host, menu, multiplicities, reverse)
        interior = {x: {leaf for leaf in group if 0 <= leaf < width} for x, group in full.items()}
        count = sum(map(len, full.values())) - sum(map(len, interior.values()))
        assert count <= 2 * size * capacities[horizon]
        records["boundary"] += count
        records["leaves"] += sum(map(len, interior.values()))
        neighbors = {leaf: {x for x in host if square(leaf - x)} for group in interior.values() for leaf in group}
        assert all(neighbors[leaf] for leaf in neighbors)
        for length in (2, 3, 4, 5, 7, 9, 11, 15):
            for start in range(-length + 1, width):
                block = {x for x in host if start <= x < start + length}
                if not block:
                    continue
                for coalition in (block, set(sorted(block)[::2])):
                    captured, high_checks = verify_coalition(host, interior, neighbors, coalition, start,
                                                            length, width, capacities)
                    records.update(windows=1, nonzero_windows=bool(captured), degree_windows=high_checks)
            records["sampled_exhaustively"] += check_random_block_formula(host, interior, neighbors, length, True)
            records["sampling_cases"] += 1
    assert repeated >= 0 and collisions >= 0
    return records


if __name__ == "__main__":
    adjacency, cliques, extendable = clique_search(97)
    capacities = capacities_from_ends(97, adjacency, extendable)
    total = Counter()
    for width, horizon, size in ((13, 8, 2), (23, 18, 2), (35, 32, 3), (48, 32, 3), (73, 18, 2), (92, 32, 3)):
        for mask in islice(cliques((1 << width) - 1, capacities[width]), 5):
            total.update(check_host(points(mask), width, horizon, size, capacities))
            total["exact_hosts"] += 1
    assert total["degree_windows"] and total["sampled_exhaustively"] and total["boundary"]
    print("Exact interior private leaves and localized coalition checks", dict(total))
