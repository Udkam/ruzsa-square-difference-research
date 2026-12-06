"""Check square-root candidates and matchings on finite integer windows."""

from itertools import combinations, product
from math import isqrt
from random import Random

from check_first_square_capacity_increment import clique_search
from check_record_middle_digit_roots import capacities_from_ends, points


def square(value):
    return value > 0 and isqrt(value) ** 2 == value


def candidate_graph(template, width, gap, order):
    radius = width // 3
    offsets = [order * (root * root - gap)
               for root in range(isqrt(gap - radius - 1) + 1, isqrt(gap + radius) + 1)
               if root * root != gap]
    left_position = tuple(x for x in template if x >= radius)
    right_position = tuple(x for x in template if x < width - radius)
    sign, sources = max(((-1, left_position), (1, right_position)), key=lambda pair: len(pair[1]))
    active_offsets = [offset for offset in offsets if sign * offset > 0]
    return {x: tuple(x + offset for offset in active_offsets) for x in sources}


def allocated_targets(graph, copies):
    owner = {}

    def augment(label, visited):
        source, _ = label
        for target in graph[source]:
            if target in visited:
                continue
            visited.add(target)
            if target not in owner or augment(owner[target], visited):
                owner[target] = label
                return True
        return False

    for source in graph:
        for copy in range(copies):
            assert augment((source, copy), set()), (source, copy)
    assert len(owner) == copies * len(graph)
    return {target: label[0] for target, label in owner.items()}


def check_codegrees():
    width = 73
    adjacency, cliques, extendable = clique_search(width)
    capacity = capacities_from_ends(width, adjacency, extendable)[width]
    exact = points(next(cliques((1 << width) - 1, capacity)))
    count = 0
    maximum = 0
    for gap in range(width, 4 * width + 1):
        for order in (-1, 1):
            graph = candidate_graph(exact, width, gap, order)
            for source, targets in graph.items():
                for target in targets:
                    assert 0 <= target < width
                    assert square(gap + order * (target - source))
            for left, right in combinations(graph, 2):
                shared = set(graph[left]).intersection(graph[right])
                factors = set()
                for target in shared:
                    root_left = isqrt(gap + order * (target - left))
                    root_right = isqrt(gap + order * (target - right))
                    factors.add(abs(root_left - root_right))
                    assert abs((root_left - root_right) * (root_left + root_right)) == abs(left - right)
                assert len(factors) == len(shared)
                maximum = max(maximum, len(shared))
            count += 1
    return capacity, count, maximum


def check_allocations_and_marks():
    digits = (0, 2, 5, 7, 10, 12, 15, 17, 20, 22)
    width = 25 ** 3
    template = tuple(a + 25 * b + 625 * c for a, b, c in product(digits, repeat=3))
    assert all(not square(abs(left - right)) for left, right in combinations(template, 2))
    layouts = [(width + increment, order) for increment in (0, 117, 433) for order in (-1, 1)]
    allocations = {layout: allocated_targets(candidate_graph(template, width, *layout), 2)
                   for layout in layouts}
    random = Random(60115)
    for _ in range(500):
        marks = {y for y in range(width) if random.random() < 0.0015}
        safe = {y for y in marks if all(not square(abs(y - other)) for other in marks)}
        witnesses = {}
        for layout, allocation in allocations.items():
            pairs = {}
            for target in sorted(safe.intersection(allocation)):
                pairs.setdefault(allocation[target], target)
            witnesses[layout] = tuple(pairs.items())
        if min(map(len, witnesses.values())) >= 2:
            break
    else:
        raise AssertionError("No common marked set passed the finite layout check")
    edited = safe | {x for x in template if all(not square(abs(x - y)) for y in marks)}
    assert all(not square(abs(left - right)) for left, right in combinations(edited, 2))
    for (gap, order), pairs in witnesses.items():
        assert len(set(x for x, _ in pairs)) == len(set(y for _, y in pairs)) == len(pairs)
        for source, target in pairs:
            assert source in template and target in edited
            assert square(gap + order * (target - source))
    return tuple(len(witnesses[layout]) for layout in layouts), len(marks), len(safe), len(edited)


if __name__ == "__main__":
    print("Exact capacity, ordered gap tests, maximum codegree:", check_codegrees())
    print("Matched pairs at six layouts, marks, safe marks, edited size:", check_allocations_and_marks())
