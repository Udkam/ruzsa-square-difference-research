"""Check exact square-free digit information and barriers to local exchanges."""

from collections import Counter
from math import isqrt, prod
from pathlib import Path
import sys

from check_first_square_capacity_increment import clique_search

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "research"))
from square_block_experiment import extremizers


def digit_score(points, cuts):
    score = 1
    for cut in cuts:
        row_counts = Counter(x // cut for x in points)
        column_counts = Counter(x % cut for x in points)
        score *= prod(count**count for count in row_counts.values())
        score *= prod(count**count for count in column_counts.values())
    return score


def check_trap(host, cuts, trap, scores, near_count, unchanged_radius, improving_radius):
    assert trap in host
    values = {points: digit_score(points, cuts) for points in host}
    local, best = scores
    assert values[trap] == local
    assert max(values.values()) == best
    trap_set = set(trap)
    distances = {points: len(trap_set.difference(points)) for points in host if points != trap}
    nearby = [points for points, distance in distances.items() if distance <= 2]
    assert len(nearby) == near_count
    assert all(values[points] < local for points in nearby)
    assert min(d for points, d in distances.items() if values[points] >= local) == unchanged_radius
    assert min(d for points, d in distances.items() if values[points] > local) == improving_radius
    return {points for points, value in values.items() if value == best}


def verify_capacity_factors():
    _, _, exists = clique_search(50)
    capacity = {2: 1, 3: 2, 4: 2, 8: 4, 9: 4, 16: 7, 25: 10, 27: 10, 32: 10, 50: 14}
    for n, size in capacity.items():
        mask = (1 << n) - 1
        assert exists(mask, size) and not exists(mask, size + 1)
    for width, rows in ((9, 3), (4, 8), (16, 2), (25, 2)):
        assert capacity[width * rows] > capacity[width] * capacity[rows]


def conflict_components(old, new):
    removed, inserted = set(old).difference(new), set(new).difference(old)
    adjacency = {x: set() for x in removed | inserted}
    for x in removed:
        for y in inserted:
            difference = abs(x - y)
            if isqrt(difference)**2 == difference:
                adjacency[x].add(y)
                adjacency[y].add(x)
    components = set()
    while adjacency:
        start = next(iter(adjacency))
        seen, remaining = {start}, [start]
        while remaining:
            for y in adjacency.pop(remaining.pop()).difference(seen):
                seen.add(y)
                remaining.append(y)
        components.add((frozenset(seen & removed), frozenset(seen & inserted)))
    return components


def check_component_interaction(host, base4):
    first = (frozenset((4, 9, 14)), frozenset((0, 5, 29)))
    second = (frozenset((22, 27)), frozenset((2, 31)))
    initial = frozenset(base4)
    first_only = (initial - first[0]) | first[1]
    second_only = (initial - second[0]) | second[1]
    both = (first_only - second[0]) | second[1]
    assert conflict_components(initial, both) == {first, second}
    for points in (first_only, second_only, both):
        assert tuple(sorted(points)) in host
    scores = [digit_score(points, (4,)) for points in (initial, first_only, second_only, both)]
    assert scores == [2985984, 1259712, 746496, 5038848]
    assert scores[0] * scores[3] == 16 * scores[1] * scores[2]


def main():
    verify_capacity_factors()
    n27 = extremizers(27)
    n32 = extremizers(32)
    assert len(n27) == 11 and all(len(points) == 10 for points in n27)
    assert len(n32) == 117 and all(len(points) == 10 for points in n32)
    base9 = (2, 5, 7, 10, 12, 15, 17, 20, 22, 25)
    base4 = (4, 7, 9, 12, 14, 17, 19, 22, 24, 27)
    middle = (9, 11, 14, 16, 19, 21, 24, 26, 29, 31)
    assert len(check_trap(n27, (9,), base9, (2985984, 16777216), 1, 6, 7)) == 2
    best_low = check_trap(n32, (4,), base4, (2985984, 28311552), 10, 4, 5)
    best_joint = check_trap(n32, (4, 16), middle, (66395327975424, 338151365148672), 12, 4, 4)
    assert best_low == best_joint and len(best_low) == 2
    best_high = {points for points in n32 if digit_score(points, (16,)) == 22235661}
    assert max(digit_score(points, (16,)) for points in n32) == 22235661
    assert len(best_high) == 8 and middle in best_high
    assert best_low.isdisjoint(best_high)

    first_better27 = (0, 3, 5, 8, 13, 15, 18, 20, 23, 26)
    first_better32 = (3, 8, 11, 16, 18, 21, 23, 26, 29, 31)
    for old, new, host, cuts, size in (
        (base9, first_better27, n27, (9,), 7),
        (middle, first_better32, n32, (4, 16), 4),
    ):
        assert new in host and digit_score(new, cuts) > digit_score(old, cuts)
        [(removed, inserted)] = conflict_components(old, new)
        assert len(removed) == len(inserted) == size
    check_component_interaction(n32, base4)

    print("Digit grid width,row-count: exact non-product at (9,3), (4,8), (16,2), (25,2)")
    print("I27: 11 exact hosts, radius-5 strict trap at cut 9, first improvement at radius 7")
    print("I32: 117 exact hosts, radius-3 strict traps for cut 4 and paired cuts 4,16")
    print("I32: the independently optimal supports for cuts 4 and 16 are disjoint")
    print("I32 cut 4: two separately adverse, disjoint square-conflict components jointly improve")


if __name__ == "__main__":
    main()
