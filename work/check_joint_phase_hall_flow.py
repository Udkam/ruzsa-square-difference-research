"""Exact phase-switch min cuts on full interval square extremizers."""

from collections import deque
from itertools import combinations, product
from math import isqrt
from random import Random

from check_directed_class_path_covers import two_layers
from check_first_square_capacity_increment import clique_search
from check_stable_thin_wing_square_cuts import exact_intervals, maximum_matching


def min_cut_value(size, arcs, source, sink):
    residual = [dict() for _ in range(size)]
    for a, b, cap in arcs:
        residual[a][b] = residual[a].get(b, 0) + cap
        residual[b].setdefault(a, 0)
    total = 0
    while True:
        path = {source: None}
        queue = deque([source])
        while queue and sink not in path:
            a = queue.popleft()
            for b, cap in residual[a].items():
                if cap and b not in path:
                    path[b] = a
                    queue.append(b)
        if sink not in path:
            return total, set(path)
        chain = []
        b = sink
        while b != source:
            a = path[b]
            chain.append((a, b))
            b = a
        amount = min(residual[a][b] for a, b in chain)
        for a, b in chain:
            residual[a][b] -= amount
            residual[b][a] += amount
        total += amount


def joint_cuts(graphs, marks, priority, switch_cost):
    labels = sorted(graphs[0])
    size = len(labels)
    count = len(graphs)
    label_index = {label: i for i, label in enumerate(labels)}
    source, sink = 2 * count * size, 2 * count * size + 1
    unlimited = priority * count * size + 1
    arcs = []
    for i, (graph, forced) in enumerate(zip(graphs, marks)):
        left, right = 2 * i * size, (2 * i + 1) * size
        tails, heads = (set(side) for side in zip(*forced)) if forced else (set(), set())
        assert len(tails) == len(heads) == len(forced)
        assert all(b in graph[a] for a, b in forced)
        for a, j in label_index.items():
            if a not in tails:
                arcs.append((source, left + j, priority))
            if a not in heads:
                arcs.append((right + j, sink, priority))
            arcs.extend((left + j, right + label_index[b], unlimited) for b in graph[a])
            if i:
                previous = left - 2 * size + j
                arcs.extend(((previous, left + j, switch_cost), (left + j, previous, switch_cost)))
    value, chosen = min_cut_value(sink + 1, arcs, source, sink)
    cuts = [{a for a, j in label_index.items() if 2 * i * size + j in chosen} for i in range(count)]
    return value, cuts


def retained_matching_size(graph, forced):
    tails, heads = (set(side) for side in zip(*forced)) if forced else (set(), set())
    residual = {a: bs - heads for a, bs in graph.items() if a not in tails}
    return len(maximum_matching(residual))


def check_score(graph, forced, cut):
    tails, heads = (set(side) for side in zip(*forced)) if forced else (set(), set())
    neighbours = set().union(*(graph[a] for a in cut))
    direct = len(set(graph) - (tails | cut)) + len(neighbours - heads)
    blocked = sum(a not in cut and b in neighbours for a, b in forced)
    assert direct == len(graph) - len(forced) - blocked + len(neighbours) - len(cut)
    return direct


def minimum_switch(graphs, marks):
    size = len(graphs[0])
    priority = (len(graphs) - 1) * size + 1
    value, cuts = joint_cuts(graphs, marks, priority, 1)
    base, switches = divmod(value, priority)
    expect = sum(retained_matching_size(g, f) for g, f in zip(graphs, marks))
    assert base == expect
    assert sum(len(a ^ b) for a, b in zip(cuts, cuts[1:])) == switches
    assert sum(check_score(g, f, w) for g, f, w in zip(graphs, marks, cuts)) == base
    return switches, cuts


def brute_objective(graphs, marks, priority, switch_cost):
    labels = sorted(graphs[0])
    subsets = [set(part) for r in range(len(labels) + 1) for part in combinations(labels, r)]
    cost = [{frozenset(w): check_score(g, f, w) for w in subsets} for g, f in zip(graphs, marks)]
    value = {frozenset(w): priority * cost[0][frozenset(w)] for w in subsets}
    for table in cost[1:]:
        value = {
            w: priority * local + min(old_cost + switch_cost * len(old ^ w) for old, old_cost in value.items())
            for w, local in table.items()
        }
    return min(value.values())


def random_forced(graph, rng):
    edges = [(a, b) for a, right in graph.items() for b in right]
    rng.shuffle(edges)
    tails, heads, forced = set(), set(), []
    for a, b in edges:
        if a not in tails and b not in heads and rng.randrange(3):
            tails.add(a)
            heads.add(b)
            forced.append((a, b))
    return forced


def check_exact_flow_formulas():
    capacities, hosts = exact_intervals(31)
    rng = Random(20261204)
    instances = 0
    for n in range(12, 22):
        host = hosts[n]
        assert len(host) == capacities[n]
        for phases in ((1, 2), (1, 3), (1, 2, 3)):
            graphs = [two_layers(host, h) for h in phases]
            marks = [random_forced(g, rng) for g in graphs]
            for priority, price in ((1, 1), (3, 1), (1, 4)):
                actual, cuts = joint_cuts(graphs, marks, priority, price)
                assert actual == brute_objective(graphs, marks, priority, price)
                assert actual == priority * sum(check_score(g, f, w) for g, f, w in zip(graphs, marks, cuts)) + price * sum(
                    len(a ^ b) for a, b in zip(cuts, cuts[1:])
                )
                instances += 1
            minimum_switch(graphs, marks)
    return instances


def reachable(arcs, seed):
    seen = {seed}
    pending = [seed]
    while pending:
        for point in arcs[pending.pop()] - seen:
            seen.add(point)
            pending.append(point)
    return seen


def tight_blocker_range(graph, forced_edge):
    matching = {b: a for a, b in maximum_matching(graph)}
    assert len(matching) == len(graph)
    arrows = {a: {matching[b] for b in adjacent} for a, adjacent in graph.items()}
    reverse = {b: {a for a in arrows if b in arrows[a]} for b in arrows}
    tail, head = forced_edge
    least = reachable(arrows, matching[head])
    greatest = set(graph) - reachable(reverse, tail)
    assert least <= greatest
    return least, greatest


def check_exact_plateau_certificates():
    _, _, extendable = clique_search(91)
    fixtures = (
        (63, {0, 2, 5, 7, 10, 12, 20, 40, 42, 47, 50, 52, 55, 57, 60, 62},
         [[(12, 2)], [(40, 2)]], 6, 1),
        (87, {0, 6, 8, 11, 13, 19, 21, 26, 32, 34, 39, 45, 52, 58, 63, 65, 71, 73, 76, 78, 84, 86},
         [[(65, 0)], [(52, 34)]], 13, 1),
        (89, {0, 2, 10, 13, 15, 20, 23, 28, 30, 33, 41, 47, 54, 60, 65, 68, 73, 75, 78, 80, 86, 88},
         [[(88, 23), (30, 13), (65, 28), (60, 10), (41, 15)], [(68, 2), (47, 20)]], 12, 3),
    )
    for n, host, marks, expected_switch, expected_common in fixtures:
        size = len(host)
        assert min(host) >= 0 and max(host) < n
        assert not extendable((1 << (n + 2)) - 1, size + 1)
        assert all(isqrt(abs(a - b)) ** 2 != abs(a - b) for a, b in combinations(host, 2))
        graphs = [two_layers(host, h) for h in (1, 2)]
        assert all(a > b + h for h, forced in enumerate(marks, 1) for a, b in forced)
        assert all(len(maximum_matching(g)) == size for g in graphs)
        base = [retained_matching_size(g, f) for g, f in zip(graphs, marks)]
        assert all(b + len(f) < size for b, f in zip(base, marks))
        switches, _ = minimum_switch(graphs, marks)
        assert switches == expected_switch
        common_cost, common = joint_cuts(graphs, marks, 1, 2 * size + 1)
        assert common[0] == common[1]
        assert common_cost - sum(base) == expected_common
        if n == 87:
            first, second = [tight_blocker_range(g, f[0]) for g, f in zip(graphs, marks)]
            assert first == (host - {65}, host - {65})
            assert second == ({0}, {0, 8, 13, 21, 34, 65, 73, 78, 86})
            assert len(first[0] - second[1]) == switches
            assert check_score(graphs[1], marks[1], second[1] - {65}) == base[1]
        if n == 89:
            for priority in (1, 2, 5, 9, 10, 13):
                value, _ = joint_cuts(graphs, marks, priority, 1)
                assert value - priority * sum(base) == min(priority + 2, 12)
            _, cuts = joint_cuts(graphs, marks, 2, 1)
            assert len(cuts[0] ^ cuts[1]) == 2
            assert sum(check_score(g, f, w) - b for g, f, w, b in zip(graphs, marks, cuts, base)) == 1
        print(f"Exact plateau {n}--{n + 2}, size {size}, "
              f"{switches} required label switches, common loss {expected_common}.")


def check_exact_boundary_choices():
    limit = 41
    _, cliques, extendable = clique_search(limit)
    capacity = 0
    phases = sinks = replacements = 0
    for n in range(1, limit + 1):
        universe = (1 << n) - 1
        capacity += extendable(universe, capacity + 1)
        minimum_sum = earliest = None
        for mask in cliques(universe, capacity):
            points = tuple(x for x in range(n) if mask >> x & 1)
            if minimum_sum is None or sum(points) < sum(minimum_sum):
                minimum_sum = points
            if earliest is None or points < earliest:
                earliest = points
        for criterion, chosen in enumerate((minimum_sum, earliest)):
            host = set(chosen)
            for h in range(1, min(n, 9)):
                graph = two_layers(host, h)
                pairing = dict(maximum_matching(graph))
                if h in (1, 4):
                    pairing = {x: x for x in host}
                    assert all(x in graph[x] for x in host)
                if len(pairing) < capacity:
                    continue
                inverse = {b: a for a, b in pairing.items()}
                arrows = {a: {inverse[b] for b in ns} for a, ns in graph.items()}
                boundary = {x for x in host if x < h}
                reach = {a: reachable(arrows, a) for a in host}
                components = {frozenset(part) for a, part in reach.items() if all(a in reach[b] for b in part)}
                nonforward = {a for a, b in pairing.items() if a >= b + h}
                assert len(components) <= len(boundary) + len(nonforward)
                if h == 1:
                    assert 0 in host and all(0 in part for part in reach.values())
                for part in components:
                    sinks += 1
                    if part & boundary:
                        continue
                    old = {pairing[a] for a in part}
                    assert old == set().union(*(graph[a] for a in part))
                    moved = {a - h for a in part}
                    replacement = moved | (host - old)
                    assert len(replacement) == capacity
                    assert min(replacement) >= 0 and max(replacement) < n
                    assert all(isqrt(b - a) ** 2 != b - a for a, b in combinations(sorted(replacement), 2))
                    if criterion == 0:
                        assert sum(moved) >= sum(old)
                    else:
                        assert min(old) <= min(moved)
                        assert not (old ^ moved) or min(old ^ moved) in old
                    replacements += 1
                phases += 1
    return phases, sinks, replacements


def check_incompatible_exact_prefixes():
    capacities, _ = exact_intervals(40)
    assert (capacities[23], capacities[38], capacities[40]) == (10, 12, 12)
    _, cliques, _ = clique_search(40)
    pairs = [
        ((mask & ((1 << 23) - 1)).bit_count(), (mask & ((1 << 38) - 1)).bit_count())
        for mask in cliques((1 << 40) - 1, capacities[40])
    ]
    assert len(pairs) == 66
    assert max(first for first, _ in pairs) == 10
    assert max(second for _, second in pairs) == 12
    assert (10, 12) not in pairs


if __name__ == "__main__":
    print(f"Verified {check_exact_flow_formulas()} priced multi-phase cuts by exhaustive search.")
    check_exact_plateau_certificates()
    phases, sinks, replacements = check_exact_boundary_choices()
    print(f"Checked {phases} exact phase graphs, {sinks} terminal components, {replacements} internal reoptima.")
    check_incompatible_exact_prefixes()
    print("No one of the 66 exact sets on I_40 attains both prefix maxima at 23 and 38.")
