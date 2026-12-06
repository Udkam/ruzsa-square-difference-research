"""Exact signed-polarity cuts for real integer square repair graphs."""

from itertools import combinations
from math import isqrt
from random import Random

from check_first_square_capacity_increment import clique_search
from check_joint_phase_hall_flow import min_cut_value


def square_edge(x, y):
    distance = abs(x - y)
    return distance > 0 and isqrt(distance) ** 2 == distance


def get_graph(old, donors):
    edges = {pair for pair in combinations(sorted(donors), 2) if square_edge(*pair)}
    neighbours = {a: {v for v in donors if square_edge(v, a)} for a in old}
    return edges, {a: adjacent for a, adjacent in neighbours.items() if adjacent}


def bad_pairs(edges, neighbours, colors):
    return [pair for pair in combinations(sorted(neighbours), 2)
            if pair not in edges and colors[pair[0]] != colors[pair[1]]]


def compatible_colors(donors, edges, neighbours):
    relations = {v: [] for v in donors}

    def add_relation(u, v, parity):
        relations[u].append((v, parity))
        relations[v].append((u, parity))

    for u, v in edges:
        add_relation(u, v, 1)
    for adjacent in neighbours.values():
        for u, v in combinations(sorted(adjacent), 2):
            if (u, v) not in edges:
                add_relation(u, v, 0)

    colors = {}
    for v in sorted(donors):
        if v in colors:
            continue
        colors[v] = 0
        queue = [v]
        for u in queue:
            for w, parity in relations[u]:
                required = colors[u] ^ parity
                if w in colors and colors[w] != required:
                    return None
                if w not in colors:
                    colors[w] = required
                    queue.append(w)
    return colors


def net_cost(removed, neighbours):
    return len(removed) - sum(adjacent <= removed for adjacent in neighbours.values())


def brute_cost(donors, edges, neighbours):
    vertices = sorted(donors)
    indices = {v: i for i, v in enumerate(vertices)}
    edge_masks = [(1 << indices[u]) | (1 << indices[v]) for u, v in edges]
    blocker_masks = [sum(1 << indices[v] for v in adjacent)
                     for adjacent in neighbours.values()]
    return min(mask.bit_count() - sum(mask & blockers == blockers
                                      for blockers in blocker_masks)
               for mask in range(1 << len(vertices))
               if all(mask & edge for edge in edge_masks))


def cut_cost(donors, edges, neighbours, colors):
    vertices = sorted(donors)
    position = {v: i for i, v in enumerate(vertices)}
    costs = [1 if colors[v] == 0 else -1 for v in vertices]
    constant = sum(colors[v] for v in vertices)
    implications = []
    for u, v in edges:
        if colors[u] == 0:
            u, v = v, u
        implications.append((position[u], position[v]))

    for adjacent in neighbours.values():
        assert not bad_pairs(edges, adjacent, colors)
        left = [position[v] for v in adjacent if colors[v] == 0]
        right = [position[v] for v in adjacent if colors[v] == 1]
        if left:
            minimum = len(costs)
            costs.append(-1)
            implications.extend((minimum, j) for j in left)
        else:
            constant -= 1
        if right:
            maximum = len(costs)
            costs.append(1)
            implications.extend((j, maximum) for j in right)

    large = 1 + sum(abs(cost) for cost in costs)
    arcs = [(u, v, large) for u, v in implications]
    source, sink = len(costs), len(costs) + 1
    for i, cost in enumerate(costs):
        if cost > 0:
            arcs.append((i, sink, cost))
        else:
            arcs.append((source, i, -cost))
            constant += cost
    value, reachable = min_cut_value(len(costs) + 2, arcs, source, sink)
    removed = {v for v in vertices if (position[v] in reachable) != bool(colors[v])}
    assert all(u in removed or v in removed for u, v in edges)
    assert net_cost(removed, neighbours) == value + constant
    return value + constant, removed


def main():
    old = {2, 7, 9, 12, 14, 17, 19, 22, 24, 29}
    left = {0, 3, 5, 10, 15, 20, 27, 32, 37}
    right = {4, 31, 34, 36}
    donors = left | right
    for legal in (old, left, right):
        assert not any(square_edge(x, y) for x, y in combinations(legal, 2))
    _, _, exists = clique_search(38)
    assert exists((1 << 30) - 1, 10) and not exists((1 << 30) - 1, 11)
    assert exists((1 << 38) - 1, 12) and not exists((1 << 38) - 1, 13)
    assert 11**4 * 30**3 < 10**4 * 38**3 < 12**4 * 30**3

    edges, neighbours = get_graph(old, donors)
    assert len(donors) == 13 and len(neighbours) == 9
    assert len(left) - sum(bool(s & left) for s in neighbours.values()) == 1
    assert len(right) - sum(bool(s & right) for s in neighbours.values()) == 1
    original = {v: int(v in right) for v in donors}
    assert bad_pairs(edges, neighbours[9], original)
    flipped = original | {34: 0}
    assert all(not bad_pairs(edges, adjacent, flipped) for adjacent in neighbours.values())
    assert brute_cost(donors, edges, {}) == 3
    best, _ = cut_cost(donors, edges, neighbours, flipped)
    assert best == brute_cost(donors, edges, neighbours) == 2
    removed = {4, 31, 36}
    assert net_cost(removed, neighbours) == best
    assert [a for a, adjacent in neighbours.items() if adjacent <= removed] == [22]
    print('Full ambient fixture: exact cut cost 2 versus raw cover cost 3; capacity gain 2.')

    sample_rng = Random(73038)
    for _ in range(64):
        sample = {v for v in donors if sample_rng.random() < 0.75}
        sample_edges, sample_neighbours = get_graph(old, sample)
        cost, _ = cut_cost(sample, sample_edges, sample_neighbours, flipped)
        assert cost == brute_cost(sample, sample_edges, sample_neighbours)
    print('64 sampled compatible subgraphs: exact cut agrees with direct enumeration.')

    rng = Random(3038)
    exact = 0
    approximate = 0
    failed_submodularity = 0
    for _ in range(192):
        universe = list(set(range(38)) - old)
        rng.shuffle(universe)
        left, right = set(), set()
        for x in universe:
            side = rng.choice([left, right])
            if len(side) < 5 and all(not square_edge(x, y) for y in side):
                side.add(x)
        donors = left | right
        edges, neighbours = get_graph(old, donors)
        colors = {v: int(v in right) for v in donors}
        for adjacent in neighbours.values():
            for u, v in bad_pairs(edges, adjacent, colors):
                reduction = (net_cost(donors, neighbours)
                             + net_cost(donors - {u, v}, neighbours)
                             - net_cost(donors - {u}, neighbours)
                             - net_cost(donors - {v}, neighbours))
                assert reduction == -sum({u, v} <= s for s in neighbours.values()) < 0
                failed_submodularity += 1
        switched = compatible_colors(donors, edges, neighbours)
        optimum = brute_cost(donors, edges, neighbours)
        if switched is None:
            compatible = {a: s for a, s in neighbours.items() if not bad_pairs(edges, s, colors)}
            cost, removed = cut_cost(donors, edges, compatible, colors)
            assert cost == brute_cost(donors, edges, compatible)
            assert optimum <= net_cost(removed, neighbours) <= cost
            assert cost <= optimum + len(neighbours) - len(compatible)
            approximate += 1
        else:
            cost, _ = cut_cost(donors, edges, neighbours, switched)
            assert cost == optimum
            exact += 1
    print(f'Real donor graphs: {exact} exact and {approximate} exception-budget cuts; '
          f'{failed_submodularity} witnessed failed submodular squares.')


if __name__ == '__main__':
    main()
