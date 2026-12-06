"""Verify the weighted trajectory estimate and two exact three-layer fixtures."""

from collections import Counter
from functools import lru_cache
from itertools import combinations, product
from math import isqrt
from random import Random

from check_stable_thin_wing_square_cuts import exact_intervals, maximum_matching


def conflict(a, b):
    gap = abs(a - b)
    return isqrt(gap) ** 2 == gap


@lru_cache(maxsize=None)
def actual_codegree(width):
    neighbours = [
        sum(1 << y for y in range(width) if conflict(x, y))
        for x in range(width)
    ]
    maximum = max(
        ((a & b).bit_count() for a, b in combinations(neighbours, 2)),
        default=0,
    )
    divisor_counts = [0] * width
    for divisor in range(1, width):
        for n in range(divisor, width, divisor):
            divisor_counts[n] += 1
    assert maximum <= 6 * max(divisor_counts)
    return maximum


def trajectory_conflicts(physical, width, capacity):
    occupancy = Counter(physical)
    n = len(physical)
    assert max(occupancy.values()) <= capacity
    overlap = sum(
        a * b
        for x, a in occupancy.items()
        for y, b in occupancy.items()
        if conflict(x, y)
    )
    assert overlap ** 2 <= (
        n * capacity * overlap + capacity * actual_codegree(width) * n ** 3
    )
    return (overlap - n) // 2


def layer_edges(points, shift):
    return {x: {y for y in points if conflict(x, y + shift)} for x in points}


def triangle_options(points, middle, end):
    first_pair = layer_edges(points, middle)
    second_pair = layer_edges(points, end - middle)
    last_pair = layer_edges(points, end)
    return {
        x: {(y, z) for y in first_pair[x] for z in second_pair[y] & last_pair[x]}
        for x in points
    }


def max_triangle_packing(options):
    options = sorted(options.values(), key=len)

    @lru_cache(maxsize=None)
    def search(i, used_middle, used_end):
        if i == len(options):
            return 0
        best = 0
        for y, z in options[i]:
            ybit, zbit = 1 << y, 1 << z
            if not (used_middle & ybit or used_end & zbit):
                size = 1 + search(i + 1, used_middle | ybit, used_end | zbit)
                best = max(best, size)
                if best == len(options) - i:
                    return best
        return max(best, search(i + 1, used_middle, used_end))

    return search(0, 0, 0)


def check_fixtures(capacities):
    first = (0, 2, 5, 7)
    second = (0, 5, 10, 13, 15, 18, 20, 23, 37, 42, 44, 47, 50, 52, 55, 57)
    for n, end, middle, points in ((8, 2, 1, first), (58, 5, 2, second)):
        assert all(0 <= x < n for x in points)
        assert not any(conflict(x, y) for x, y in combinations(points, 2))
        assert len(points) == capacities[n] == capacities[n + end]
        for shift in {middle, end - middle, end}:
            assert len(maximum_matching(layer_edges(points, shift))) == len(points)
        options = triangle_options(points, middle, end)
        first_labels = {x for x, pairs in options.items() if pairs}
        middle_labels = {y for pairs in options.values() for y, _ in pairs}
        end_labels = {z for pairs in options.values() for _, z in pairs}
        if n == 8:
            assert (len(first_labels), len(middle_labels), len(end_labels)) == (2, 4, 2)
        else:
            assert first_labels == middle_labels == end_labels == set(points)
            assert {z for x in (0, 13, 50) for _, z in options[x]} == {20, 44}
            assert max_triangle_packing(options) == len(points) - 1


def check_weighted_trajectories(capacities, hosts):
    checked = 0
    for q in (1, 2, 3, 5):
        for labels in product(sorted(hosts[8]), repeat=4):
            width = 8 + 3 * q * q
            physical = [x + q * q * i for i, x in enumerate(labels)]
            trajectory_conflicts(physical, width, capacities[len(labels)])
            checked += 1
    rng = Random(210897)
    for n, q, count in product((20, 39, 58, 74), (1, 2, 3, 4), (5, 9, 15)):
        for _ in range(10):
            labels = rng.choices(sorted(hosts[n]), k=count)
            physical = [x + q * q * i for i, x in enumerate(labels)]
            trajectory_conflicts(physical, n + q * q * (count - 1), capacities[count])
            checked += 1
    return checked


def check_common_indexings(capacities, hosts):
    checked = 0
    rng = Random(388115)
    for n in range(2, 75):
        points = sorted(hosts[n])
        for end in range(2, min(11, len(capacities) - n)):
            if capacities[n + end] != capacities[n]:
                continue
            matching = {
                shift: dict(maximum_matching(layer_edges(points, shift)))
                for shift in range(1, end + 1)
            }
            assert all(len(permutation) == len(points) for permutation in matching.values())
            coherent_candidate = [dict(zip(points, points))] + [
                matching[shift] for shift in range(1, end + 1)
            ]
            arbitrary_indexing = [
                dict(zip(points, rng.sample(points, len(points))))
                for _ in range(end + 1)
            ]
            for indexings in (coherent_candidate, arbitrary_indexing):
                for x in points:
                    orbit = [indexing[x] + i for i, indexing in enumerate(indexings)]
                    agreements = sum(
                        matching[j - i][indexings[i][x]] == indexings[j][x]
                        for i, j in combinations(range(end + 1), 2)
                    )
                    assert agreements <= trajectory_conflicts(
                        orbit, n + end, capacities[end + 1]
                    )
                    checked += 1
    return checked


if __name__ == "__main__":
    capacities, hosts = exact_intervals(84)
    check_fixtures(capacities)
    print("Two exact three-layer platforms, and triangle-packing optimum 15 at I58")
    print(f"{check_weighted_trajectories(capacities, hosts)} weighted trajectory estimates")
    print(f"{check_common_indexings(capacities, hosts)} label-wise matching agreement counts")
