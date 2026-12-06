"""Verify fixed-root witness families against increasing hole maps."""

from bisect import bisect_right
from itertools import combinations, combinations_with_replacement
from math import isqrt
from random import Random

from check_first_square_capacity_increment import clique_search
from check_record_middle_digit_roots import capacities_from_ends, points


def conflict(left, right):
    distance = abs(left - right)
    return isqrt(distance) ** 2 == distance


def plant_witnesses(width, holes, root, repeats, old):
    square_gap = root ** 2
    assert 7 * width <= 8 * square_gap and 12 * square_gap <= 11 * width
    length = width // (12 * (holes + 1))
    assert length > holes
    planted = set()
    assignments = {}
    for index in range(holes + 1):
        left = index * length
        for difference in range(1, holes + 1):
            gap = square_gap - difference
            assert not conflict(0, gap)
            placements = []
            for _ in range(repeats):
                possible = [
                    (x, x + gap)
                    for x in range(left + difference, left + length)
                    if all(not conflict(a, x) and not conflict(a, x + gap) for a in planted)
                ]
                assert possible, (width, holes, index, difference, planted)
                pair = min(possible, key=lambda pair: sum(any(conflict(a, x) for x in pair) for a in old))
                placements.append(pair)
                planted.update(pair)
            assignments[index, difference] = placements
    remaining = {x for x in old if all(not conflict(x, y) for y in planted)}
    finished = remaining | planted
    assert all(not conflict(a, b) for a, b in combinations(finished, 2))
    return length, assignments, finished


def check_map(jumps, width, holes, root, length, assignments, repeats):
    def shift(value):
        return bisect_right(jumps, value)

    assert all(1 <= value < width for value in jumps) and len(jumps) <= holes
    assert any(width <= 4 * (value - 1) <= 3 * width for value in jumps)
    assert width - 1 + shift(width - 1) < width + holes
    for index in range(holes + 1):
        left = index * length
        right = left + root ** 2
        if shift(left) != shift(left + length - 1) or shift(right) != shift(right + length - 1):
            continue
        difference = shift(right) - shift(left)
        assert 1 <= difference <= holes
        chosen_pairs = assignments[index, difference]
        assert len({value for pair in chosen_pairs for value in pair}) == 2 * repeats
        assert all(y + shift(y) - x - shift(x) == root ** 2 for x, y in chosen_pairs)
        return
    raise AssertionError("No constant cell pair")


def greedy_legal_set(width):
    result = []
    for x in range(width):
        if all(not conflict(x, y) for y in result):
            result.append(x)
    return result


if __name__ == "__main__":
    adjacency, cliques, extendable = clique_search(90)
    maximum = capacities_from_ends(90, adjacency, extendable)[90]
    exact = points(next(cliques((1 << 90) - 1, maximum)))
    fixtures = [(90, 1, 9, 1, exact), (600, 2, 23, 1, greedy_legal_set(600))]
    generator = Random(20261205)
    checked_maps = checked_matching_edges = 0
    for width, holes, root, repeats, old in fixtures + [(3000, 3, 52, 2, greedy_legal_set(3000))]:
        length, assignments, finished = plant_witnesses(width, holes, root, repeats, old)
        assert all(x in finished for pairs in assignments.values() for pair in pairs for x in pair)
        if holes <= 2:
            choices = (
                jumps
                for count in range(1, holes + 1)
                for jumps in combinations_with_replacement(range(1, width), count)
            )
        else:
            choices = (
                sorted(generator.randrange(1, width) for _ in range(holes))
                for _ in range(4096)
            )
        for jumps in choices:
            if not any(width <= 4 * (value - 1) <= 3 * width for value in jumps):
                continue
            check_map(jumps, width, holes, root, length, assignments, repeats)
            checked_maps += 1
            checked_matching_edges += repeats
    print("Verified interior hole maps, matched true output edges", checked_maps, checked_matching_edges)
