"""Check the true jump 97 to 92 and both compression inequalities at 35."""

from itertools import combinations
from math import isqrt
from pathlib import Path
from runpy import run_path


DIRECT_BETTER = (0, 2, 5, 10, 12, 17, 22, 24, 29, 32, 34)
SEQUENTIAL_BETTER = (0, 6, 11, 14, 19, 21, 24, 26, 29, 32, 34)
COMMON = (0, 2, 7, 12, 17, 22, 24, 29, 67, 72, 74, 79, 84, 89, 94, 96)
FIRST_PATH = (0, 2, 12, 94, 96)
SECOND_PATH = (0, 17, 22, 24, 29, 79, 96)


def feasible(points, width):
    return (all(0 <= x < width for x in points)
            and all(isqrt(abs(b - a)) ** 2 != abs(b - a)
                    for a, b in combinations(points, 2)))


def slack(first, second):
    distance = abs(first - second)
    root = isqrt(distance)
    assert root * root != distance
    if first < second:
        return distance - root * root - 1
    return (root + 1) ** 2 - 1 - distance


def chamber_shortening(points, width):
    count = len(points)
    distances = [
        [0 if first == second else slack(first, second) for second in points]
        for first in points
    ]
    for middle, row_middle in enumerate(distances):
        for row_first in distances:
            prefix = row_first[middle]
            for last, suffix in enumerate(row_middle):
                row_first[last] = min(row_first[last], prefix + suffix)
    return min(width - 1 + first - second + distances[i][j]
               for i, first in enumerate(points) for j, second in enumerate(points))


def deletion_budget(points, width):
    return max(chamber_shortening(points[:index] + points[index + 1:], width)
               for index in range(len(points)))


def jump_capacities(adjacency, exists, last_width):
    result = [0, 1]
    for width in range(2, last_width + 1):
        last = width - 1
        end_compatible = bool(adjacency[0] & (1 << last))
        candidates = ((1 << width) - 1) & adjacency[0] & adjacency[last]
        jump = end_compatible and exists(candidates, result[-1] - 1)
        result.append(result[-1] + jump)
    return result


def main():
    local = Path(__file__).parent
    search = run_path(str(local / "check_first_square_capacity_increment.py"))
    compression = run_path(str(local / "check_two_position_capacity_compression.py"))
    endpoint_cut = compression["endpoint_cut"]
    adjacency, cliques, exists = search["clique_search"](97)
    capacities = jump_capacities(adjacency, exists, 97)
    assert tuple(capacities[n] for n in (22, 23, 32, 35, 91, 92, 96, 97)) == (
        9, 10, 10, 11, 22, 23, 23, 24
    )

    upper = (1 << 97) - 1
    ends = 1 | (1 << 96)
    candidates = upper & adjacency[0] & adjacency[96]
    extrema = [
        tuple(x for x in range(97) if (mask >> x) & 1)
        for mask in cliques(candidates, 22, ends)
    ]
    assert len(extrema) == 13
    assert tuple(sorted(set.intersection(*(set(points) for points in extrema)))) == COMMON
    assert not set(FIRST_PATH[1:-1]) & set(SECOND_PATH[1:-1])
    for path in (FIRST_PATH, SECOND_PATH):
        assert all(slack(first, second) == 0 for first, second in zip(path, path[1:]))
    assert all(deletion_budget(points, 97) == 2 for points in extrema)
    assert min(endpoint_cut(points, 97, 5) for points in extrema) == 2

    assert feasible(DIRECT_BETTER, 35)
    direct_labels = tuple(x for x in DIRECT_BETTER if x != 2)
    direct_witness = (0, 2, 7, 12, 14, 19, 24, 26, 29, 31)
    assert feasible(direct_witness, 32)
    assert {a - b for a, b in zip(direct_labels, direct_witness)} == {0, 3}
    assert endpoint_cut(DIRECT_BETTER, 35, 3) == 1
    assert deletion_budget(DIRECT_BETTER, 35) == 2
    assert feasible(tuple(x - 3 for x in DIRECT_BETTER[2:]), 32)

    assert feasible(SEQUENTIAL_BETTER, 35)
    assert endpoint_cut(SEQUENTIAL_BETTER, 35, 12) == 3
    assert deletion_budget(SEQUENTIAL_BETTER, 35) == 6
    sequential_labels = SEQUENTIAL_BETTER[2:]
    targets = (0, 2, 7, 10, 12, 15, 17, 20, 22)
    assert all(a - z in (11, 12) for a, z in zip(sequential_labels, targets))
    for stage in range(12):
        assert feasible(tuple(x - stage for x in sequential_labels), 35 - stage)
    assert feasible(targets, 23)

    stubborn = (0, 2, 5, 7, 10, 15, 17, 20, 22, 28, 34)
    slide = (0, 12, 14, 17, 19, 22, 24, 27, 29, 32, 34)
    assert feasible(stubborn, 35) and feasible(slide, 35)
    assert deletion_budget(stubborn, 35) == 6
    assert deletion_budget(slide, 35) == 12

    print("13 exact extrema, 312 single-deletion cases, two opposite comparisons, "
          "and the choice of a width-35 representative passed")


if __name__ == "__main__":
    main()
