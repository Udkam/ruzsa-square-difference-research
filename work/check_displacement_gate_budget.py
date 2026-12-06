"""Check weighted Hall and physical gate certificates on finite square graphs."""

from fractions import Fraction
from math import ceil, isqrt
from random import Random

from check_directed_class_path_covers import two_layers
from check_first_square_capacity_increment import clique_search
from check_joint_phase_hall_flow import min_cut_value
from check_stable_thin_wing_square_cuts import maximum_matching


def coordinates(mask):
    return tuple(point for point in range(mask.bit_length()) if mask >> point & 1)


def coordinate_minimum(cliques, mask, size):
    return min(map(coordinates, cliques(mask, size)), key=lambda points: (sum(points), points))


def original_flow(graph, supply, capacity):
    index = {label: i for i, label in enumerate(graph)}
    n = len(index)
    source, sink = 2 * n, 2 * n + 1
    unlimited = sum(supply.values()) + 1
    arcs = [(source, i, supply[a]) for a, i in index.items()]
    arcs += [(i, n + index[b], unlimited) for a, i in index.items() for b in graph[a]]
    arcs += [(n + i, sink, capacity[b]) for b, i in index.items()]
    return min_cut_value(sink + 1, arcs, source, sink)[0]


def check_gate_flow(graph, permutation, supply, capacity):
    index = {label: i for i, label in enumerate(graph)}
    n = len(index)
    source, sink = 2 * n, 2 * n + 1
    excess = {a: supply[a] - capacity[permutation[a]] for a in graph}
    total = sum(max(value, 0) for value in excess.values())
    arcs = [(source, i, excess[a]) for a, i in index.items() if excess[a] > 0]
    arcs += [(i, sink, -excess[a]) for a, i in index.items() if excess[a] < 0]
    arcs += [(i, n + index[b], total + 1) for a, i in index.items() for b in graph[a]]
    arcs += [(n + index[b], index[a], capacity[b]) for a, b in permutation.items()]
    assert min_cut_value(sink + 1, arcs, source, sink)[0] == total


def check_layers(graph, permutation, weights, price, shift, supply, capacity, unmatched):
    f_max = {b: max((weights[a] for a in graph if b in graph[a]), default=0) for b in graph}
    charged = sum(capacity[b] * (f_max[b] - weights[a]) for a, b in permutation.items())
    boundary = sum(weights[a] * (price + shift - a) for a in graph if a < shift)
    assert sum(weights[a] * (b + shift - a) for a, b in permutation.items()) <= boundary + charged
    layer_charges = 0
    for level in range(max(weights.values(), default=0)):
        cut = {a for a in graph if weights[a] > level}
        neighborhood = set().union(*(graph[a] for a in cut))
        images = {permutation[a] for a in cut}
        assert sum(supply[a] for a in cut) <= sum(capacity[b] for b in neighborhood)
        assert len(neighborhood - images) <= len(neighborhood) - len(cut) + unmatched
        layer_charges += sum(capacity[b] for b in neighborhood - images)
        layer_charges -= sum(capacity[b] for b in images - neighborhood)
    assert layer_charges == charged
    return boundary


def check_small_hosts():
    limit = 24
    _, cliques, exists = clique_search(limit)
    rng = Random(20261204)
    sizes = {0: 0}
    hosts = shift_checks = perfect = 0
    for n in range(1, limit + 1):
        mask = (1 << n) - 1
        size = sizes[n - 1]
        size += exists(mask, size + 1)
        sizes[n] = size
        minima = [coordinate_minimum(cliques, mask, k) for k in range(size + 1)]
        sums = list(map(sum, minima))
        exact_price = max(1, n - 1, ceil(max(
            Fraction(sums[size] - sums[k], size - k) for k in range(size)
        )))
        near_price = max(1, n - 1)
        near_size = max(range(size + 1), key=lambda k: near_price * k - sums[k])
        assert near_price * near_size >= (near_price - (n - 1)) * size
        for points, price in ((minima[size], exact_price), (minima[near_size], near_price)):
            max_shift = min(n, 8)
            fractional_scale = 3 * max_shift
            boundary_total = 0
            for shift in range(1, max_shift + 1):
                graph = two_layers(points, shift)
                capacity = {a: price - a for a in graph}
                supply = {a: (price + shift - a) * (a >= shift) for a in graph}
                assert original_flow(graph, supply, capacity) == sum(supply.values())
                permutation = dict(maximum_matching(graph))
                free_left = sorted(set(graph) - permutation.keys())
                free_right = sorted(set(graph) - set(permutation.values()))
                permutation.update(zip(free_left, free_right, strict=True))
                check_gate_flow(graph, permutation, supply, capacity)
                random_image = list(points)
                rng.shuffle(random_image)
                check_gate_flow(graph, dict(zip(points, random_image, strict=True)), supply, capacity)
                weights = {a: rng.randrange(4) for a in graph}
                boundary_total += check_layers(
                    graph, permutation, weights, price, shift, supply, capacity, len(free_left)
                )
                perfect += not free_left
                shift_checks += 1
            assert boundary_total <= fractional_scale * (price + max_shift) * sizes[max_shift]
            hosts += 1
    print(f"Small intervals checked: {limit}, host/price pairs: {hosts}")
    print(f"Phase checks: {shift_checks}, perfect matchings: {perfect}")


def check_exact_fixture():
    n = 38
    _, cliques, exists = clique_search(n)
    mask = (1 << n) - 1
    points = coordinate_minimum(cliques, mask, 12)
    assert points == (0, 3, 5, 8, 10, 13, 15, 20, 27, 32, 34, 37)
    assert not exists(mask, 13)
    assert [sum(coordinate_minimum(cliques, mask, k)) for k in (12, 11, 10, 9)] == [204, 144, 110, 88]
    shift = 9
    graph = two_layers(points, shift)
    cut = {27, 32}
    neighborhood = set().union(*(graph[a] for a in cut))
    assert neighborhood == {27, 32, 34}
    for price in (38, 51, 52):
        demand = sum(price + shift - a for a in cut)
        available = sum(price - b for b in neighborhood)
        assert available - demand == price - 52
    for shift in range(1, n + 1):
        graph = two_layers(points, shift)
        supply = {a: (52 + shift - a) * (a >= shift) for a in graph}
        capacity = {a: 52 - a for a in graph}
        assert original_flow(graph, supply, capacity) == sum(supply.values())

    moves = {3: 2, 8: 7, 13: 12, 27: 17, 32: 22}
    assert {a - x for a, x in moves.items()} == {1, 10}
    targets = set(moves.values())
    assert len(targets) == len(moves)
    assert all(isqrt(x - y) ** 2 != x - y for x in targets for y in targets if y < x)
    joint = {
        a: (two_layers(points, a - moves[a])[a] if a in moves else set())
        for a in points
    }
    assert set().union(*(joint[a] for a in (27, 32))) == {8, 13}
    neighbors = set().union(*joint.values())
    assert neighbors == {3, 8, 13, 27, 32, 37}
    assert tuple(sorted((set(points) - neighbors) | targets)) == coordinate_minimum(cliques, mask, 11)
    for price in (52, 60):
        supply = {a: (price - moves[a] if a in moves else 0) for a in points}
        capacity = {a: price - a for a in points}
        assert original_flow(joint, supply, capacity) == sum(supply.values()) - (60 - price)
    print("Exact N=38: D=12, (mu(12), mu(11), mu(10), mu(9))=(204,144,110,88)")
    print("N=38: all single phases price 52, joint phases and weighted optimization price 60")


def check_square_phase_fixture():
    n = 53
    _, cliques, exists = clique_search(n)
    mask = (1 << n) - 1
    points = coordinate_minimum(cliques, mask, 15)
    assert points == (0, 2, 5, 8, 10, 13, 15, 20, 32, 34, 37, 39, 42, 47, 52)
    assert not exists(mask, 16)

    graph = two_layers(points, 25)
    cut = {32, 37, 42, 47}
    neighbors = set().union(*(graph[a] for a in cut))
    assert neighbors == {8, 13, 32, 37, 42, 47}
    assert len(neighbors) - len(cut) == 2
    assert sum(neighbors) - sum(a - 25 for a in cut) == 121
    for root in range(1, isqrt(n - 1) + 1):
        shift = root**2
        graph = two_layers(points, shift)
        supply = {a: (121 + 2 * (shift - a)) * (a >= shift) for a in points}
        capacity = {a: 121 - 2 * a for a in points}
        assert original_flow(graph, supply, capacity) == sum(supply.values())

    joint = {a: set() for a in points}
    joint[52] = two_layers(points, 25)[52]
    joint[39] = two_layers(points, 36)[39]
    assert isqrt(27 - 3) ** 2 != 27 - 3
    assert joint[52] == {2, 52}
    assert joint[39] == {2, 39, 52}
    for price in (61, 63):
        supply = dict.fromkeys(points, 0)
        supply.update({52: price - 27, 39: price - 3})
        capacity = {a: price - a for a in points}
        assert original_flow(joint, supply, capacity) == sum(supply.values()) - (63 - price)
    print("N=53: D=15, single square phases price 121/2, joint square phases 25 and 36 price 63")


if __name__ == "__main__":
    check_small_hosts()
    check_exact_fixture()
    check_square_phase_fixture()
