"""Exact matching and occupancy checks on unchanged finite extremizers."""

from collections import Counter
from math import isqrt

from check_first_square_capacity_increment import clique_search
from check_inter_layer_square_chords import joint_profiles
from check_record_middle_digit_roots import capacities_from_ends, points
from check_rephased_joint_chord_averages import rephase
from check_square_shift_three_layers import is_square, largest_matching


def matching_rows(host, first_gap, last_gap):
    return [sum(1 << j for j, b in enumerate(host) if first_gap <= a - b <= last_gap)
            for a in host]


def check_square_centered_union(host, width, cap):
    total = len(host)
    phase_checks = strict = shifted_checks = 0
    maxima = None
    root = isqrt(width - 1) + 1
    anchor = root ** 2
    for horizon in range(1, isqrt(width) + 1):
        components = 1 + sum(b - a > horizon for a, b in zip(host, host[1:]))
        union = largest_matching(matching_rows(host, 1, horizon))
        assert union == total - components >= total - ((width + horizon) // (horizon + 1))
        phase = [sum((a - h) in host for a in host) for h in range(1, horizon + 1)]
        assert sum(phase) <= total * (cap[horizon + 1] - 1)
        assert sum(phase) <= total * cap[horizon]
        block_count = (width + horizon) // (horizon + 1)
        assert 2 * block_count * sum(phase) >= total * (total - block_count)
        assert all(not is_square(anchor + h) for h in range(1, horizon + 1))
        phase_checks += 1
        strict += union > max(phase)
        maxima = (union, max(phase), tuple(phase))

        for offset in range(1, 5):
            block_width = offset + horizon + 1
            num_blocks = (width + block_width - 1) // block_width
            shifted = largest_matching(matching_rows(host, offset + 1, offset + horizon))
            assert shifted >= total - num_blocks * cap[offset + 1]
            shifted_checks += 1
    return phase_checks, strict, shifted_checks, maxima


def check_localized_cover(host, span, horizon, radius, cap):
    roots = [root for root in range(1, isqrt(span + horizon + radius) + 1)
             if span + 1 - radius <= root * root]
    rows_by_phase = []
    for h in range(1, horizon + 1):
        rows = [sum(1 << j for j, b in enumerate(host)
                    if abs(b - a) <= radius and is_square(span + h + b - a))
                for a in host]
        rows_by_phase.append(rows)
    total = sum(row.bit_count() for rows in rows_by_phase for row in rows)
    assert total <= len(host) * len(roots) * cap[horizon]
    assert min(largest_matching(rows) * horizon for rows in rows_by_phase) <= total
    return total > 0


def check_anchored_root_bound(capacities, cliques, spans):
    checks = 0
    for span in spans:
        for width in spans:
            length = width - span + 1
            if not 5 <= length <= min(span // 2, 16):
                continue
            horizon = length // 3
            template_width = length - horizon
            template = points(next(cliques((1 << template_width) - 1, capacities[template_width])))
            root_count = isqrt(span + length - 1) - isqrt(span - length)
            bound = len(template) * root_count * capacities[horizon]
            results = [rephase(template, span, width, h) for h in range(1, horizon + 1)]
            assert sum(crossing for crossing, _, _ in results) <= bound
            _, joint = joint_profiles(width, span, horizon)
            assert joint[-1] >= max(survivors for _, _, survivors in results)
            checks += 1
    return checks


if __name__ == "__main__":
    adjacency, cliques, extendable = clique_search(97)
    capacities = capacities_from_ends(97, adjacency, extendable)
    counts = Counter()
    large_record = Counter()
    for width in (13, 23, 35, 61, 73, 92, 97):
        for mask in cliques((1 << width) - 1, capacities[width]):
            host = points(mask)
            phases, strict, shifted, maxima = check_square_centered_union(host, width, capacities)
            counts.update(hosts=1, phases=phases, strict=strict, shifted=shifted)
            for span in (width, width + 7, 2 * width):
                for horizon in (2, 3, min(7, isqrt(width))):
                    for radius in (0, 3, width // 4):
                        if radius + horizon > span // 2:
                            continue
                        counts["localized"] += 1
                        counts["positive_localized"] += check_localized_cover(host, span, horizon, radius, capacities)
            if width == 73:
                large_record[maxima] += 1
                for h in range(1, isqrt(width) + 1):
                    assert all(is_square(width ** 2 + h + b - a) == (a - b == h)
                               for a in host for b in host)
    assert sum(large_record.values()) == 12
    assert counts["strict"] and counts["positive_localized"]
    print("Exact host and short-phase counts", dict(counts))
    print("I73, q=9, H=8: (common matching, largest single-phase matching, all counts)")
    print(sorted(large_record.items()))
    spans = [width - 1 for width in range(1, 98) if capacities[width] > capacities[width - 1]]
    assert (anchor_checks := check_anchored_root_bound(capacities, cliques, spans)) > 0
    print("Exact anchored capacities with the small-scale root count", anchor_checks)
