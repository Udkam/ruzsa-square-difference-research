"""Verify occupied third cells and a common old subset on several scales."""

from collections import Counter
from itertools import islice, product
from math import isqrt

from check_antipodal_short_square_matchings import divisor_count
from check_first_square_capacity_increment import clique_search
from check_record_middle_digit_roots import capacities_from_ends, points
from check_three_window_square_blockers import exterior_pair_neighbors, is_square_distance


def one_scale(host, width, scale, cell_width, offset, capacities, minimum_gap):
    kept = set()
    stats = Counter()
    tau = max(divisor_count(d) for d in range(1, scale))
    cap = capacities[cell_width]
    for start in range(-offset, width, scale):
        left, right = max(0, start), min(width, start + scale)
        cells = [[] for _ in range((right - left + cell_width - 1) // cell_width)]
        for x in host:
            if left <= x < right:
                cells[(x - left) // cell_width].append(x)
        occupied = [(i, cell) for i, cell in enumerate(cells) if cell]
        if not occupied:
            continue
        first_index, first = occupied[0]
        second_position = next((position for position, (index, _) in enumerate(occupied[1:], 1)
                                if (index - first_index) * cell_width >= minimum_gap), None)
        if second_position is None:
            continue
        second = occupied[second_position][1]
        candidates = {y for a, b in product(first, second) for y in exterior_pair_neighbors(a, b)
                      if y <= left - scale or y >= right - 1 + scale}
        assert len(candidates) <= 2 * len(first) * len(second) * tau
        bad_mass = 0
        bad_incidences = 0
        for _, cell in occupied[second_position + 1:]:
            witnesses = {y for y in candidates if any(is_square_distance(x, y) for x in cell)}
            if witnesses:
                bad_mass += len(cell)
                bad_incidences += len(witnesses)
                continue
            kept.update(cell)
            stats["clean_cells"] += 1
            assert all(left <= x < right for x in first + second + cell)
        assert bad_mass <= cap * bad_incidences
        assert bad_incidences <= 4 * len(candidates) * isqrt(scale)
        stats.update(parents=1, bad_mass=bad_mass, incidences=bad_incidences)
    prefix_cap = capacities[min(width, minimum_gap + cell_width)] + cap
    assert len(host) - len(kept) <= ((width + offset + scale - 1) // scale) * prefix_cap + stats["bad_mass"]
    return kept, stats


if __name__ == "__main__":
    adjacency, cliques, extendable = clique_search(97)
    capacities = capacities_from_ends(97, adjacency, extendable)
    counts = Counter()
    for width in (23, 35, 48, 58, 73, 92, 97):
        for mask in islice(cliques((1 << width) - 1, capacities[width]), 5):
            host = points(mask)
            for cell in (1, 2, 3, 4):
                for offset in (0, 3):
                    common = set(host)
                    loss_sum = 0
                    scales = 0
                    for scale in (8, 16, 32, 64):
                        if not cell * cell <= scale <= width:
                            continue
                        kept, stats = one_scale(host, width, scale, cell, offset, capacities, isqrt(scale) + 1)
                        counts.update(stats)
                        loss_sum += len(host) - len(kept)
                        common &= kept
                        scales += 1
                    assert len(host) - len(common) <= loss_sum
                    counts.update(cross_scale_menus=1, nonempty_common=bool(common),
                                  common_points=len(common), scale_checks=scales)
    fixture = (0, 2, 5, 7, 10, 15, 20, 22, 28, 33, 50, 52, 55, 57, 60, 62, 65, 67, 70, 72)
    assert len(fixture) == capacities[73]
    clean, special = one_scale(fixture, 73, 32, 1, 0, capacities, 15)
    assert 28 not in clean and special["bad_mass"] and counts["nonempty_common"]
    assert all(is_square_distance(x, 64) for x in (0, 15, 28))
    print("Actual occupied cuts and simultaneous third sites", dict(counts))
    print("Width 73 occupied bad fixture", dict(special))
