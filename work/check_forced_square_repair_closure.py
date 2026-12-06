"""Check an actual square-graph superadditivity example and all its matchings."""

from itertools import combinations, permutations
from math import isqrt
from pathlib import Path
from runpy import run_path


def square_edge(x, y):
    d = abs(x - y)
    return d > 0 and isqrt(d) ** 2 == d


def independent(points):
    return all(not square_edge(x, y) for x, y in combinations(points, 2))


def extrema(width):
    for count in range(width, -1, -1):
        answers = [frozenset(points) for points in combinations(range(width), count)
                   if independent(points)]
        if answers:
            return answers


def closure(left, right, exterior):
    forced = {i for i, x in enumerate(left)
              if any(square_edge(x, y) for y in exterior)}
    frontier = list(forced)
    while frontier:
        i = frontier.pop()
        for j, x in enumerate(left):
            if j not in forced and square_edge(right[i], x):
                forced.add(j)
                frontier.append(j)
    return frozenset(left[i] for i in forced)


def check_common_support_threshold():
    evidence = Path(__file__).parent
    cliques = run_path(str(evidence / "check_first_square_capacity_increment.py"))
    jumps = run_path(str(evidence / "check_sequential_square_jump_obstructions.py"))
    adjacency, _, exists = cliques["clique_search"](86)
    capacities = jumps["jump_capacities"](adjacency, exists, 86)
    red = (0, 2, 5, 7, 10, 12, 15, 17, 20, 22, 34, 39, 44, 52, 57,
           62, 65, 67, 72)
    blue = (3, 8, 13, 27, 32, 37, 42, 47, 50, 60, 70, 80)
    assert independent(red) and independent(blue)
    support = sum(1 << x for x in red + blue)
    for width in range(1, 86):
        assert exists(support & ((1 << width) - 1), capacities[width])
    for point, width, capacity in ((12, 13, 6), (3, 38, 12), (28, 86, 22)):
        assert capacities[width] == capacity
        assert not exists(((1 << width) - 1) ^ (1 << point), capacity)
    assert all(square_edge(a, b) for a, b in combinations((3, 12, 28), 2))
    print("common two-color support through 85; compulsory square triangle at 86")


def main():
    old = frozenset((0, 3, 5, 8))
    exterior = (12, 14)
    layers = ((), (12,), (14,), exterior)
    optima = extrema(10)
    large_optima = extrema(15)
    assert old in optima and len(optima) == 9
    assert len(large_optima[0]) == 6
    choices = [[b for b in optima if independent(b | set(s))] for s in layers]
    assert [min(len(old - b) for b in layer) for layer in choices] == [0, 2, 1, 4]
    assert [len(layer) for layer in choices] == [9, 4, 6, 3]
    matching_checks = 0
    for companion in choices[-1]:
        assert companion | set(exterior) in large_optima
        left = sorted(old - companion)
        for right in permutations(companion - old):
            if not all(square_edge(a, b) for a, b in zip(left, right)):
                continue
            for layer, allowed in zip(layers, choices):
                removed = closure(left, right, layer)
                repairs = [b for b in allowed if b <= old | companion]
                assert repairs
                assert removed == set.intersection(*(set(old - b) for b in repairs))
                assert any(old - b == removed for b in repairs)
                matching_checks += 1
    print("true capacities", len(old), len(large_optima[0]),
          "forced costs", [0, 2, 1, 4], "closure checks", matching_checks)
    check_common_support_threshold()


if __name__ == "__main__":
    main()
