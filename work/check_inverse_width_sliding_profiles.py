"""Exact reflected-piece obstructions and weighted sliding rank-window bounds."""

from functools import cache
from math import isqrt

from check_first_square_capacity_increment import clique_search
from check_record_middle_digit_roots import capacities_from_ends, points


def square(difference):
    return difference > 0 and isqrt(difference) ** 2 == difference


@cache
def shape_placements(shape, target):
    target_bits = {point: 1 << i for i, point in enumerate(target)}
    reflected = tuple(shape[-1] - point for point in reversed(shape))
    masks = set()
    for oriented in {shape, reflected}:
        for start in target:
            mask = 0
            for point in oriented:
                bit = target_bits.get(start + point)
                if bit is None:
                    break
                mask |= bit
            else:
                masks.add(mask)
    return tuple(sorted(masks))


def can_use_pieces(source, target, budget):
    size = len(source)
    placements = [[] for _ in source]
    for i, x in enumerate(source):
        for j in range(size, i, -1):
            masks = shape_placements(tuple(y - x for y in source[i:j]), target)
            if masks:
                placements[i].append((j, masks))

    independent_bound = [size] * size + [0]
    for i in range(size - 1, -1, -1):
        independent_bound[i] = 1 + min(independent_bound[j] for j, _ in placements[i])

    @cache
    def place(start, used, remaining):
        if start == size:
            return ()
        if independent_bound[start] > remaining:
            return None
        for stop, masks in placements[start]:
            if independent_bound[stop] >= remaining:
                continue
            for mask in masks:
                if mask & used:
                    continue
                rest = place(stop, used | mask, remaining - 1)
                if rest is not None:
                    return ((stop, mask),) + rest
        return None

    return place(0, 0, budget)


def check_adjacent_minima(long_hosts, short_hosts, budget):
    checked = 0
    for original in long_hosts:
        for delete in range(len(original)):
            kept = original[:delete] + original[delete + 1:]
            for target in short_hosts:
                assert can_use_pieces(kept, target, budget) is None
                checked += 1
    return checked


def reflected_profile(adjacency, clique_iterator, spans, k, width):
    """Minimum sum of k nonnegative coordinates in the width, after normalization."""
    witness = points(next(clique_iterator((1 << (spans[k - 1] + 1)) - 1, k)))
    best = sum(witness)

    def visit(last, available, remaining, total):
        nonlocal best
        if not remaining:
            best = min(best, total)
            return
        if available.bit_count() < remaining:
            return
        preview, lower = available, 0
        for offset in range(1, remaining + 1):
            bit = preview & -preview
            preview ^= bit
            lower += max(last + spans[offset], bit.bit_length() - 1)
        if total + lower >= best:
            return
        while available:
            bit = available & -available
            point = bit.bit_length() - 1
            if total + remaining * point + sum(spans[:remaining]) >= best:
                break
            available ^= bit
            visit(point, available & adjacency[point], remaining - 1, total + point)

    visit(0, adjacency[0] & ((1 << (width + 1)) - 1), k - 1, 0)
    return best


def check_sliding_profiles(adjacency, clique_iterator, capacities, hosts):
    spans = [n - 1 for n in range(1, len(capacities)) if capacities[n] > capacities[n - 1]]

    @cache
    def two_copy_capacity(shift, length):
        if length <= 0 or square(shift):
            return 0
        # Preserve the list captured by the clique search routines.
        graph, _, accepts = clique_search(length)
        graph[:] = [sum(1 << j for j in range(length) if i != j and
                        not any(square(v) for v in (abs(i - j), abs(i - j) + shift,
                                                    abs(abs(i - j) - shift))))
                    for i in range(length)]
        return next(k for k in range(capacities[length], 0, -1)
                    if accepts((1 << length) - 1, k))

    @cache
    def profile_minimum(k, width):
        return reflected_profile(adjacency, clique_iterator, spans, k, width)

    total = positive_penalties = 0
    for source in hosts:
        r, width = len(source) - 1, source[-1]
        for k in range(1, r + 1):
            residual = [source[i + k] - source[i] - spans[k] for i in range(r - k + 1)]
            total_pairs = len(residual)
            covered = penalty = 0
            for a in range(max(residual) + 1):
                covered += two_copy_capacity(spans[k] + a, width - spans[k] - a + 1)
                penalty += max(0, total_pairs - covered)
            assert covered >= total_pairs
            assert sum(residual) >= penalty
            profile = profile_minimum(k, width)
            assert k * width >= 2 * profile + total_pairs * spans[k] + penalty
            positive_penalties += penalty > 0
            total += 1
    return total, positive_penalties


if __name__ == "__main__":
    adjacency, clique_iterator, extendable = clique_search(97)
    capacities = capacities_from_ends(97, adjacency, extendable)
    assert capacities[91:98] == [22, 23, 23, 23, 23, 23, 24]
    long_hosts = [points(mask) for mask in clique_iterator((1 << 97) - 1, 24)]
    short_hosts = [points(mask) for mask in clique_iterator((1 << 92) - 1, 23)]
    assert (len(long_hosts), len(short_hosts)) == (13, 4)
    print("rigid pieces checked with budget seven", check_adjacent_minima(long_hosts, short_hosts, 7))
    hosts_86 = [points(mask) for mask in clique_iterator((1 << 86) - 1, 22)]
    assert len(hosts_86) == 2
    assert tuple(85 - x for x in reversed(hosts_86[0])) == hosts_86[1]
    widths = {capacities[n]: n for n in range(1, 98) if capacities[n] > capacities[n - 1]}
    assert widths[4] ** 2 > widths[2] * widths[8] and widths[6] ** 2 < widths[3] * widths[12]
    print("first widths fail both logarithmic midpoint directions; width 86 has no symmetric extremum")
    print("true sliding profiles and positive overlap penalties",
          check_sliding_profiles(adjacency, clique_iterator, capacities, long_hosts + short_hosts + hosts_86))
