"""Exact globally square-free fixtures for forced matching defects."""

from itertools import combinations
from math import isqrt
from random import Random

from check_directed_class_path_covers import two_layers
from check_stable_thin_wing_square_cuts import exact_intervals, maximum_matching


def square(d):
    return isqrt(d) ** 2 == d if d >= 0 else False


def legal(points):
    return all(not square(abs(a - b)) for a, b in combinations(points, 2))


def forcing_size(graph, forced):
    left = {a for a, _ in forced}
    right = {b for _, b in forced}
    assert len(left) == len(right) == len(forced)
    assert all(b in graph[a] for a, b in forced)
    available = {
        a: neighbors - right for a, neighbors in graph.items() if a not in left
    }
    return len(forced) + len(maximum_matching(available))


def hall_budget(graph, forced, sources):
    neighbors = set().union(*(graph[a] for a in sources))
    consumed = sum(a not in sources and b in neighbors for a, b in forced)
    return consumed - (len(neighbors) - len(sources)), neighbors


def exact_fixtures(capacities):
    configs = (
        (
            74,
            {0, 3, 5, 8, 13, 18, 20, 23, 26, 31, 50, 53, 55, 58, 60, 63, 65, 68, 70, 73},
            {(50, 23)},
            {0},
            {23},
        ),
        (
            61,
            {0, 2, 5, 8, 13, 19, 26, 32, 37, 40, 45, 47, 50, 52, 58, 60},
            {(40, 13)},
            {0, 5, 8, 13, 19, 26, 32, 37, 45, 58},
            {2, 5, 8, 13, 19, 26, 40, 47, 52, 60},
        ),
        (
            53,
            {0, 5, 8, 10, 13, 15, 18, 32, 37, 39, 42, 45, 47, 50, 52},
            {(37, 10), (42, 15)},
            {0, 13},
            {10, 15, 47},
        ),
        (
            89,
            {0, 2, 10, 13, 15, 20, 23, 28, 30, 33, 41, 47, 54, 60, 65, 68, 73, 75, 78, 80, 86, 88},
            {(41, 23), (86, 68)},
            {0, 10, 20, 54, 60, 65},
            {2, 23, 33, 47, 54, 68, 88},
        ),
    )
    for n, a, forced, sources, neighboring in configs:
        assert a <= set(range(n)) and legal(a)
        assert capacities[n] == capacities[n + 2] == len(a)
        graph = two_layers(a, 2)
        assert len(maximum_matching(graph)) == len(a)
        assert all(src - dst == (18 if n == 89 else 27) for src, dst in forced)
        budget, neighbors = hall_budget(graph, forced, sources)
        assert budget == 1 and neighbors == neighboring
        assert forcing_size(graph, forced) == len(a) - 1
        if n == 74:
            assert {x for x in a if x % 9 == 5} == {5, 23, 50, 68}
            assert capacities[9] == 4
            assert {(src, dst) for src in (50, 68) for dst in (5, 23) if dst in graph[src]} == forced
        if n == 61:
            assert all(len(graph[src]) >= 2 for src in sources)
        if n in (53, 89):
            assert all(forcing_size(graph, {edge}) == len(a) for edge in forced)
        if n == 89:
            assert {x % 9 for edge in forced for x in edge} == {5}
    return len(configs)


def gadget(p):
    assert p % 8 == 3
    residue = next(r for r in range(1, p) if (r * r + 2) % p == 0)
    lift = (-(residue * residue + 2) // p * pow(2 * residue, -1, p)) % p
    r = residue + p * lift + p * p
    a = {0, 2, r * r + 4, r * r + 6}
    edge = (r * r + 4, 2)
    assert p * p < r < 2 * p * p and (r * r + 2) % (p * p) == 0
    assert 2 not in {x * x % p for x in range(p)} and legal(a)
    graph = two_layers(a, 2)
    assert graph[0] == {2}
    assert forcing_size(graph, set()) == 4
    assert forcing_size(graph, {edge}) == 3
    return a, edge


def verify_lift(p, depth, seed):
    q = 25 ** depth
    guard, phase = 13, 2 * 13 ** 2 * q
    pattern, mark = gadget(p)
    labels = {0}
    place = 1
    for _ in range(depth):
        labels = {
            a + (b + 5 * j) * place
            for a in labels for b in (0, 2) for j in range(5)
        }
        place *= 25
    blocks = [
        {guard ** 2 * (p * p * c + q * a) for a in pattern} for c in sorted(labels)
    ]
    marked = {
        tuple(guard ** 2 * (p * p * c + q * a) for a in mark) for c in labels
    }
    background = {2 + guard ** 2 * x for x in seed}
    groups = blocks + [background]
    points = set().union(*groups)
    assert sum(map(len, groups)) == len(points) and legal(points)
    assert len({x % (p * p) for edge in marked for x in edge}) == 1
    assert min(a for a, _ in marked) - max(b for _, b in marked) > 4 * phase
    group_of = {a: index for index, group in enumerate(groups) for a in group}
    graph = two_layers(points, phase)
    assert all(group_of[a] == group_of[b] for a, neighbors in graph.items() for b in neighbors)
    assert forcing_size(graph, set()) - forcing_size(graph, marked) == len(marked) == 10 ** depth
    return len(marked)


def small_hall_identities():
    rng = Random(17761)
    checked = 0
    for n in range(2, 8):
        nodes = set(range(n))
        for _ in range(35):
            graph = {a: {b for b in nodes if a == b or rng.randrange(4) == 0} for a in nodes}
            edges = [(a, b) for a in nodes for b in graph[a]]
            rng.shuffle(edges)
            forced, left, right = set(), set(), set()
            for a, b in edges[:n]:
                if a not in left and b not in right:
                    forced.add((a, b))
                    left.add(a)
                    right.add(b)
            max_budget = max(
                hall_budget(graph, forced, set(subset))[0]
                for r in range(n + 1) for subset in combinations(range(n), r)
            )
            assert n - forcing_size(graph, forced) == max_budget
            checked += 1
    return checked


def reach(graph, seeds):
    closed = set(seeds)
    pending = list(closed)
    while pending:
        vertex = pending.pop()
        fresh = graph[vertex] - closed
        closed.update(fresh)
        pending.extend(sorted(fresh))
    return closed


def check_common_tight_cut(capacities):
    host = {0, 2, 5, 8, 13, 19, 26, 32, 37, 40, 45, 47, 50, 52, 58, 60}
    assert legal(host) and capacities[61] == capacities[63] == len(host)
    combined = {a: set() for a in host}
    required, excluded = set(), set()
    for shift, tail, head in ((1, 45, 40), (2, 58, 52)):
        graph = two_layers(host, shift)
        inverse_matching = {b: a for a, b in maximum_matching(graph)}
        assert set(inverse_matching) == host and head in graph[tail]
        contracted = {a: {inverse_matching[b] for b in graph[a]} for a in host}
        for a in host:
            combined[a].update(contracted[a])
        seed = inverse_matching[head]
        cut = reach(contracted, {seed})
        budget, neighbors = hall_budget(graph, {(tail, head)}, cut)
        assert tail not in cut and head in neighbors and len(neighbors) == len(cut) and budget == 1
        assert forcing_size(graph, {(tail, head)}) == len(host) - 1
        required.add(seed)
        excluded.add(tail)
    joint_cut = reach(combined, required)
    assert excluded <= joint_cut
    return len(joint_cut)


if __name__ == "__main__":
    capacities, hosts = exact_intervals(91)
    print(f"{exact_fixtures(capacities)} genuine exact interval plateaus")
    print(f"Two exact phases need different tight cuts; joint closure size {check_common_tight_cut(capacities)}")
    ps = (3, 11, 19, 43, 59, 67)
    for p in ps:
        gadget(p)
    print(f"{len(ps)} prime-dependent arithmetic gadgets")
    lifts = sum(verify_lift(p, depth, hosts[17]) for p in ps[:3] for depth in (1, 2))
    print(f"{lifts} simultaneous designated arcs over six modular lifts")
    print(f"{small_hall_identities()} exact finite Hall-defect identities")
