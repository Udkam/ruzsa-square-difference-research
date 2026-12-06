"""Check actual square repairs and directed separator charges on small windows."""

from itertools import combinations, product
from math import isqrt

from check_complete_window_coupling_hall_deficit import (
    DUAL,
    WIDTH,
    compatible,
    independent,
)


def square_edges(points):
    return {
        (x, y) for x, y in combinations(sorted(points), 2)
        if isqrt(y - x) ** 2 == y - x
    }


def interval_capacity(width):
    vertices = range(width)
    for size in range(width, -1, -1):
        if any(not square_edges(support) for support in combinations(vertices, size)):
            return size
    raise AssertionError("the empty support must be admissible")


def single_edge_check():
    width = 8
    seed = {0, 2, 5, 7}
    assert [interval_capacity(n) for n in (7, 8, 9)] == [3, 4, 4]
    stride = 32**2 - (width - 1)
    right = {stride + x for x in seed}
    assert square_edges(seed | right) == {(0, stride + width - 1)}
    assert not square_edges({x + 1 for x in seed} | right)


def star_checks():
    seed = frozenset((0, 2, 5, 7))
    centers = (0, 32**2, 64**2, 96**2)
    points = {center + x for center in centers for x in seed}
    expected = {(x, center + x) for center in centers[1:] for x in seed}
    assert square_edges(points) == expected
    labels = sorted(seed)
    masks = [
        {label for index, label in enumerate(labels) if (mask >> index) & 1}
        for mask in range(1 << len(labels))
    ]
    strict = 0
    for root, first, second in product(masks, repeat=3):
        central = root | first | second
        deletions = central | {
            center + x
            for center, marks in zip(centers[1:], (root, first, second))
            for x in seed - marks
        }
        assert not square_edges(points - deletions)
        owned_cost = len(root) + sum(len(seed - marks) for marks in (root, first, second))
        bound = owned_cost + len(first - root) + len(second - root)
        assert bound - len(deletions) == len((first & second) - root)
        strict += bound > len(deletions)
    assert not square_edges(points - seed)
    assert len(seed) == len({(x, centers[1] + x) for x in seed})
    assert strict > 0
    return len(masks) ** 3, strict


def directed_dual_example():
    states = [mask for mask in range(1 << WIDTH) if independent(mask)]
    top = [mask for mask in states if mask.bit_count() == 6]
    raw = {
        state: max(value - (target & ~state).bit_count()
                   for target, value in zip(top, DUAL))
        for state in states
    }
    assert all(raw[mask] == value for mask, value in zip(top, DUAL))
    for mask in states:
        for position in range(WIDTH):
            if mask >> position & 1:
                assert raw[mask] - raw[mask ^ (1 << position)] in (0, 1)
    feasible = [(a, b) for a, b in product(states, repeat=2) if compatible(a, b)]
    assert max(raw[a] + raw[b] for a, b in feasible) == 0
    assert sum(raw[a] for a in top) == 1
    return len(feasible)


def disjoint_separator_laws():
    states = ({0, 2, 5, 7}, {1, 3, 6, 8})
    centers = tuple(32**2 * center for center in (0, 16, 25, 41))
    physical = {center + x for center in centers for x in range(9)}
    expected = {
        (left + x, right + x)
        for left, right in combinations(centers, 2)
        if (left, right) != (centers[0], centers[3])
        for x in range(9)
    }
    internal = {edge for center in centers for edge in square_edges(range(center, center + 9))}
    assert square_edges(physical) - internal == expected
    root_scenarios = [(1 - color, color, color) for color in range(2)]
    child_scenarios = [(1 - color, color, 1 - color) for color in range(2)]
    assert {(a[1], a[2]) for a in root_scenarios}.isdisjoint(
        {(b[0], b[1]) for b in child_scenarios}
    )
    for root, child in zip(root_scenarios, child_scenarios):
        assert root[2] == child[1]
        for bag, assignment in ((range(3), root), (range(1, 4), child)):
            chosen = {
                centers[i] + x
                for i, bit in zip(bag, assignment)
                if i != 1
                for x in states[bit]
            }
            assert not square_edges(chosen)
        initial = {
            centers[i] + x
            for i, bit in enumerate((*root, child[-1]))
            for x in states[bit]
        }
        kept = initial - {centers[1] + x for x in states[root[1]]}
        assert len(initial) - len(kept) == 4
        assert not square_edges(kept)
    for bits in product(range(2), repeat=4):
        i, j = next((i, j) for i, j in combinations(range(3), 2) if bits[i] == bits[j])
        assert len({(centers[i] + x, centers[j] + x) for x in states[bits[i]]}
                   & expected) == 4


if __name__ == "__main__":
    single_edge_check()
    cases, strict_cases = star_checks()
    feasible = directed_dual_example()
    disjoint_separator_laws()
    print(f"Exact one-edge example; {cases} star repairs ({strict_cases} strict budgets).")
    print(f"Directed dual on {feasible} legal unions gives the exact cost 1/7.")
    print("Disjoint original separator laws give identical retained laws at cost four.")
