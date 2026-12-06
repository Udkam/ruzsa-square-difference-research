"""Check joint square-safe rank windows against separate slack layers."""

from collections import Counter
from itertools import combinations
from math import isqrt

from check_first_square_capacity_increment import clique_search
from check_inverse_width_sliding_profiles import reflected_profile
from check_record_middle_digit_roots import capacities_from_ends, points


def square(value):
    return value > 0 and isqrt(value) ** 2 == value


def joint_profiles(width, span, horizon, anchored=True):
    chords = []
    for slack in range(horizon + 1):
        length = span + slack
        if square(length):
            continue
        for left in range(width - length + 1):
            right = left + length
            if anchored and any(square(distance) for distance in
                                (left, right, width - left, width - right)):
                continue
            chords.append((slack, left, right))

    graph, _, extendable = clique_search(len(chords))
    graph[:] = [0] * len(chords)
    for i, j in combinations(range(len(chords)), 2):
        _, left, right = chords[i]
        _, start, end = chords[j]
        if (left - start) * (right - end) <= 0:
            continue
        if any(square(abs(first - second)) for first in (left, right) for second in (start, end)):
            continue
        graph[i] |= 1 << j
        graph[j] |= 1 << i

    def capacity(mask, start=0):
        while extendable(mask, start + 1):
            start += 1
        return start

    separate = []
    joint = []
    whole = 0
    for slack in range(horizon + 1):
        layer = sum(1 << i for i, chord in enumerate(chords) if chord[0] == slack)
        whole |= layer
        separate.append(capacity(layer))
        joint.append(capacity(whole, joint[-1] if joint else 0))
    return separate, joint


def sum_tail_deficits(caps, demand):
    return sum(max(demand - capacity, 0) for capacity in caps)


def check_finite_joint_spans(spans, capacities, adjacency, cliques):
    width, rank = 72, 10
    assert capacities[width + 1] == 20 and spans[rank] == 34
    layers, joint = joint_profiles(width, spans[rank], 5)
    unanchored_layers, unanchored_joint = joint_profiles(width, spans[rank], 5, anchored=False)
    print("W=72, k=10 anchored layers and joint", layers, joint)
    print("W=72, k=10 free layers and joint", unanchored_layers, unanchored_joint)
    assert layers == [7, 8, 0, 7, 7, 9] and joint == [7, 8, 8, 9, 9, 9]
    assert unanchored_joint == [9] * 6
    demand = capacities[width + 1] - rank
    tails = Counter()
    for mask in cliques((1 << (width + 1)) - 1, capacities[width + 1]):
        host = points(mask)
        slack = [right - left - spans[rank] for left, right in zip(host, host[rank:])]
        assert sum(slack) >= sum_tail_deficits(joint, demand)
        assert max(slack) >= 6
        tails[(sum(slack), max(slack))] += 1
    assert sum(tails.values()) == 12
    assert min(total for total, _ in tails) == 112
    print("W=72 exact hosts by total and maximum slack", dict(sorted(tails.items())))

    width, rank, target_rank = 32, 2, 10
    assert all(width >= spans[i] + spans[target_rank - i] for i in range(1, target_rank))
    demand = target_rank - rank + 1
    assert reflected_profile(adjacency, cliques, spans, rank, width) == 2
    budget = rank * width - 4 - demand * spans[rank]
    assert budget == 15
    layers, joint = joint_profiles(width, spans[rank], budget)
    unanchored_layers, unanchored_joint = joint_profiles(width, spans[rank], budget, anchored=False)
    print("W=32, k=2 anchored layers and joint", layers, joint)
    print("W=32, k=2 free layers and joint", unanchored_layers, unanchored_joint)
    assert joint == unanchored_joint == [8] * 16
    assert sum_tail_deficits(joint, demand) > budget
    running = 0
    separate_total = 0
    for capacity in layers:
        running += capacity
        separate_total += max(demand - running, 0)
    assert separate_total == 1
    print("W=32 slack lower bounds for separate / joint layers", separate_total, sum_tail_deficits(joint, demand))


def check_jump_coloring(spans, cliques):
    covers = [0] * len(spans)
    edges_by_length = []
    for length in range(1, len(spans)):
        graph, _, extendable = clique_search(length)
        graph[:] = [sum(1 << j for j in range(length) if i != j and
                        not square(abs(spans[i + 1] - spans[j + 1]))) for i in range(length)]
        covers[length] = next(length - size for size in range(length, 0, -1)
                              if extendable((1 << length) - 1, size))
        edges_by_length.append(sum(square(y - x) for x, y in combinations(spans[1:length + 1], 2)))

    for width in (22, 34, 72, 91, 96):
        rank = spans.index(width)
        host_count = 0
        totals = []
        for mask in cliques((1 << (width + 1)) - 1, rank + 1):
            host = points(mask)
            row_total = 0
            for i in range(rank):
                residual = tuple(host[j] - host[i] - spans[j - i] for j in range(i + 1, rank + 1))
                assert min(residual) >= 0
                assert sum(value > 0 for value in residual) >= covers[rank - i]
                for k, l in combinations(range(rank - i), 2):
                    if square(spans[l + 1] - spans[k + 1]):
                        assert residual[l] != residual[k]
                row_total += sum(residual)
            assert row_total >= sum(covers[:rank + 1])
            totals.append(row_total)
            host_count += 1
        print("W, rank, edges, cover, prefix cover sum, least true slack, hosts",
              width, rank, edges_by_length[rank - 1], covers[rank],
              sum(covers[:rank + 1]), min(totals), host_count)

    assert covers[23] == 6 and sum(covers[:24]) == 45


def check_root_free_bands(spans, capacities):
    windows = 0
    for k, span in enumerate(spans[1:], 1):
        for width in spans[k + 1:]:
            length = width - span + 1
            if length > span or any(square(distance) for distance in range(span - length + 1, width + 1)):
                break
            demand = capacities[width + 1] - k
            residual = length - spans[capacities[length] - 1] - 1
            _, joint = joint_profiles(width, span, residual)
            assert joint[-1] == capacities[length]
            assert joint[0] >= capacities[length] - 2 * isqrt(length - 1)
            assert sum_tail_deficits(joint, demand) <= residual * 2 * isqrt(length - 1)
            windows += 1
    assert windows > 0
    print("true root-free crossbands and anchored joint slack bounds", windows)


if __name__ == "__main__":
    adjacency, cliques, extendable = clique_search(97)
    capacities = capacities_from_ends(97, adjacency, extendable)
    spans = [length - 1 for length in range(1, len(capacities)) if capacities[length] > capacities[length - 1]]
    check_finite_joint_spans(spans, capacities, adjacency, cliques)
    check_jump_coloring(spans, cliques)
    check_root_free_bands(spans, capacities)
