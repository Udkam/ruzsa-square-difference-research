"""Exact local transport budgets for prefix-weighted square-free optima."""

from fractions import Fraction
from itertools import combinations
from math import isqrt

from check_directed_class_path_covers import two_layers
from check_first_square_capacity_increment import clique_search
from check_stable_thin_wing_square_cuts import maximum_matching


def powerset(points):
    points = sorted(points)
    for k in range(len(points) + 1):
        for subset in combinations(points, k):
            yield set(subset)


def legal(points):
    return all(isqrt(b - a) ** 2 != b - a for a, b in combinations(sorted(points), 2))


def weighted_optimum(candidates, penalty, weight):
    def score(points):
        return penalty * len(points) + sum(map(weight, points))

    return set(max(candidates, key=lambda a: (score(a), len(a), tuple(-v for v in sorted(a)))))


def verify_cut(host, graph, matching, phase, cut, penalty, weight):
    left_kept = {a for a in cut if a >= phase}
    near = set().union(*(graph[a] for a in cut))
    near_kept = set().union(*(graph[a] for a in left_kept))
    remainder = host - near_kept
    shifted = {a - phase for a in left_kept}
    assert not shifted & remainder
    replacement = shifted | remainder
    assert legal(replacement) and replacement <= set(range(max(host) + 1))
    s = len(near) - len(cut)
    b = len(cut - left_kept)
    u = sum(a not in matching for a in cut)
    s_kept = len(near_kept) - len(left_kept)
    assert len(replacement) == len(host) - s_kept
    assert sum(map(weight, replacement)) - sum(map(weight, host)) <= penalty * s_kept
    transport = sum(weight(a - phase) - weight(matching[a]) for a in cut if a in matching)
    rhs = (penalty + 1) * s + u + (penalty + 2) * b
    assert transport <= rhs
    return s, b, u, transport, rhs


def check_local_matching(host, interval, penalty):
    outside = host - interval
    outside_fraction = penalty / (penalty + 1)
    neighbors = {
        a: {b for b in host if isqrt(abs(a - b)) ** 2 == abs(a - b)}
        for a in interval
    }
    checks = 0
    for candidate in powerset(interval):
        if not candidate or not legal(candidate):
            continue
        adjacent = set().union(*(neighbors[a] for a in candidate))
        assert len(adjacent & interval) + outside_fraction * len(adjacent - interval) >= len(candidate)
        for forbidden in powerset(outside):
            graph = {a: neighbors[a] - forbidden for a in candidate}
            tolerated = int(outside_fraction * len(forbidden))
            assert len(maximum_matching(graph)) >= len(candidate) - tolerated
            checks += 1
    return checks


def check_candidates():
    _, cliques, extendable = clique_search(20)
    capacity = layouts = cuts = negative = equality = aggregate = nonextreme = localized = 0
    local_matches = 0
    for width in range(1, 21):
        full = (1 << width) - 1
        capacity += extendable(full, capacity + 1)
        if width == 4:
            window_capacity = capacity
        if width == 5:
            boundary_capacity = capacity
        if width < 7:
            continue
        candidates = [
            {a for a in range(width) if mask >> a & 1}
            for size in range(capacity + 1) for mask in cliques(full, size)
        ]
        for threshold in range(1, width, 3):
            for penalty in (Fraction(1, 3), Fraction(2), Fraction(7)):
                for kind in ("prefix", "ramp", "window"):
                    if kind == "prefix":
                        weight = lambda a: int(a < threshold)
                    elif kind == "window":
                        weight = lambda a: int(threshold <= a < threshold + 4)
                    else:
                        weight = lambda a: Fraction(max(0, min(4, threshold + 4 - a)), 4)
                    host = weighted_optimum(candidates, penalty, weight)
                    assert (penalty + 1) * len(host) >= penalty * capacity
                    if kind == "window":
                        assert penalty * (capacity - len(host)) <= window_capacity
                        interval = set(range(threshold, min(threshold + 4, width)))
                        local_matches += check_local_matching(host, interval, penalty)
                    nonextreme += len(host) < capacity
                    chosen = []
                    for phase in (1, 2, 3, 4, 5):
                        graph = two_layers(host, phase)
                        maximum = dict(maximum_matching(graph))
                        if phase in (1, 4):
                            maximum = {a: a for a in host}
                            assert all(a in graph[a] for a in host)
                        partial = {a: b for i, (a, b) in enumerate(maximum.items()) if i % 3}
                        for matching in (maximum, partial):
                            for cut in powerset(host):
                                s, _, _, transport, rhs = verify_cut(
                                    host, graph, matching, phase, cut, penalty, weight
                                )
                                if kind == "prefix":
                                    forward = sum(a - phase < threshold <= b for a, b in matching.items() if a in cut)
                                    backward = sum(b < threshold <= a - phase for a, b in matching.items() if a in cut)
                                    assert transport == forward - backward
                                    if phase in (1, 4) and matching == maximum:
                                        assert backward == 0
                                        assert forward == sum(threshold <= a < threshold + phase for a in cut)
                                elif kind == "window" and cut and all(
                                    threshold <= a - phase < threshold + 4 for a in cut
                                ):
                                    outside = sum(
                                        not threshold <= b < threshold + 4
                                        for b in set().union(*(graph[a] for a in cut))
                                    )
                                    assert outside <= (penalty + 1) * s
                                    localized += 1
                                cuts += 1
                                negative += s < 0
                                equality += transport == rhs
                        cut = {a for a in host if (a + phase) % 4 != 0}
                        chosen.append((phase, maximum, graph, cut))
                    usage = max(sum(a in cut for _, _, _, cut in chosen) for a in host)
                    boundary = sum(sum(a < h for a in cut) for h, _, _, cut in chosen)
                    assert boundary <= usage * sum(a < 5 for a in host) <= usage * boundary_capacity
                    reports = [
                        verify_cut(host, graph, matching, h, cut, penalty, weight)
                        for h, matching, graph, cut in chosen
                    ]
                    assert sum(report[3] for report in reports) <= sum(
                        report[4] for report in reports
                    ) + (penalty + 2) * (usage * boundary_capacity - boundary)
                    aggregate += 1
                    layouts += 1
    return layouts, nonextreme, cuts, negative, equality, aggregate, localized, local_matches


def check_smaller_weighted_optimum():
    _, cliques, extendable = clique_search(38)
    full = (1 << 38) - 1
    prefix = (1 << 23) - 1
    assert extendable(full, 12) and not extendable(full, 13)
    assert extendable(prefix, 10) and not extendable(prefix, 11)
    witnesses = [next(cliques(prefix, 10))]
    witnesses.extend(cliques(full, 11))
    witnesses.extend(cliques(full, 12))
    candidates = [{a for a in range(38) if mask >> a & 1} for mask in witnesses]
    # Sizes at most ten cannot beat the ten-point prefix witness.
    penalty = Fraction(1, 4)
    weight = lambda a: int(a < 23)
    optimum = weighted_optimum(candidates, penalty, weight)
    assert len(optimum) < 12
    return len(optimum)


if __name__ == "__main__":
    layouts, nonextreme, cuts, negative, equality, aggregate, localized, local_matches = check_candidates()
    print(f"{layouts} exact weighted optima, including {nonextreme} smaller than D(N)")
    print(f"{cuts} cut budgets, {negative} with negative slack, {equality} tight inequalities")
    print(f"{aggregate} physical boundary aggregations across overlapping phase cuts")
    print(f"{localized} nonempty localized cuts, and an exact weighted optimum with "
          f"{check_smaller_weighted_optimum()} points versus D(38)=12")
    print(f"{local_matches} local matchings after arbitrary outside deletions")
