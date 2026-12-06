"""Verify root counts, anchored rephasing and true jump-window averaging inputs."""

from itertools import combinations, product
from math import isqrt

from check_first_square_capacity_increment import clique_search
from check_inter_layer_square_chords import joint_profiles, square
from check_record_middle_digit_roots import capacities_from_ends, points


def crossing_conflicts(template, span, slack):
    return [(left, right) for left, right in product(template, repeat=2)
            if square(span + slack + right - left)]


def rephase(template, span, width, slack):
    crossing = crossing_conflicts(template, span, slack)
    anchor_bad = {point for point in template if any(square(distance) for distance in
                  (point, width - point, span + slack + point, width - span - slack - point))}
    survivors = set(template) - anchor_bad - {left for left, _ in crossing}
    endpoints = {0, width} | survivors | {span + slack + point for point in survivors}
    assert all(not square(abs(x - y)) for x, y in combinations(endpoints, 2))
    return len(crossing), len(anchor_bad), len(survivors)


def fixed_shift_palette(good):
    uncovered = set(good)
    shifts = set().union(*good.values())
    chosen = []
    while uncovered:
        shift = max(shifts, key=lambda h: sum(h in good[span] for span in uncovered))
        left = {span for span in uncovered if shift not in good[span]}
        assert 2 * len(left) <= len(uncovered)
        uncovered = left
        chosen.append(shift)
    return chosen


def check_rephased_bounds(capacities, cliques, spans):
    exact_cap_checks = root_windows = strict_rephasings = palette_checks = 0
    for length, horizon in ((5, 1), (8, 2), (12, 3), (16, 4), (20, 5), (24, 7)):
        template_size = capacities[length - horizon]
        template = points(next(cliques((1 << (length - horizon)) - 1, template_size)))
        good = {}
        for span in spans:
            width = span + length - 1
            if span < 2 * length or square(width):
                continue
            minimum_square_spacing = isqrt(span)
            average_bound = template_size ** 2 * (1 + horizon // minimum_square_spacing)
            anchor_bound = 2 * isqrt(length - 1) + 2 * (1 + (length - 1) // minimum_square_spacing)
            results = [rephase(template, span, width, slack) for slack in range(horizon + 1)]
            assert sum(crossing for crossing, _, _ in results) <= average_bound
            assert all(anchored <= anchor_bound for _, anchored, _ in results)
            good[span] = {slack for slack, (crossing, _, _) in enumerate(results)
                          if crossing * (horizon + 1) <= 2 * average_bound}
            assert 2 * len(good[span]) >= horizon + 1
            root_windows += any(square(difference) for difference in range(span - length + 1, width + 1))
            best = max(survivors for _, _, survivors in results)
            strict_rephasings += best > results[0][2]
            if width in spans:
                _, joint = joint_profiles(width, span, horizon)
                assert joint[-1] >= best
                assert joint[-1] >= capacities[length] - capacities[horizon] - anchor_bound - (
                    average_bound // (horizon + 1))
                exact_cap_checks += 1
        if good:
            palette = fixed_shift_palette(good)
            assert all(set(palette) & choices for choices in good.values())
            assert len(palette) <= len(good).bit_length()
            palette_checks += 1
    assert exact_cap_checks and root_windows and strict_rephasings and palette_checks
    print("true joint caps, crossbands with roots, improved shifts, common palettes",
          exact_cap_checks, root_windows, strict_rephasings, palette_checks)


def check_jump_averaging_inputs(capacities, spans):
    local_windows = root_neighborhoods = gap_sums = 0
    span_set = set(spans)
    for first, last in combinations(range(len(capacities) - 1), 2):
        count = sum(first <= span <= last for span in spans)
        assert count == capacities[last + 1] - capacities[first] <= capacities[last - first + 1]
        local_windows += 1
    for root in range(1, isqrt(len(capacities) - 2) + 1):
        for radius in range(1, 13):
            neighborhood = range(max(0, root * root - radius), min(len(capacities) - 1, root * root + radius + 1))
            assert len(span_set.intersection(neighborhood)) <= capacities[len(neighborhood)]
            root_neighborhoods += 1
    for start, end in combinations(range(len(spans)), 2):
        for jump in range(1, len(spans) - end):
            assert sum(spans[i + jump] - spans[i] for i in range(start, end + 1)) <= jump * (spans[end + jump] - spans[start])
            gap_sums += 1
    print("exact local jump counts, root neighborhoods, telescoping gap sums",
          local_windows, root_neighborhoods, gap_sums)


if __name__ == "__main__":
    adjacency, cliques, extendable = clique_search(97)
    capacities = capacities_from_ends(97, adjacency, extendable)
    spans = [width - 1 for width in range(1, 98) if capacities[width] > capacities[width - 1]]
    check_rephased_bounds(capacities, cliques, spans)
    check_jump_averaging_inputs(capacities, spans)
