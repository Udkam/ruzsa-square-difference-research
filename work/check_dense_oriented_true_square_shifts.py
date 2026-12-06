"""Verify simultaneous orientation against genuine integer conflict edges."""

from itertools import combinations
from math import isqrt

from check_stable_thin_wing_square_cuts import exact_intervals, maximum_matching


def signed_root(gap):
    magnitude = abs(gap)
    root = isqrt(magnitude)
    return root if root * root == magnitude else None


def phase_graph(points, shift):
    return {
        x: {y for y in points if signed_root(y + shift - x) is not None}
        for x in points
    }


def deep_triangles(edges, height):
    count = 0
    for (x, y), phases_xy in edges.items():
        for (a, z), phases_yz in edges.items():
            if a != y or (z, x) not in edges or x != min(x, y, z):
                continue
            for first in phases_xy:
                for second in phases_yz:
                    for third in edges[z, x]:
                        gaps = (y + first - x, z + second - y, x + third - z)
                        if min(map(abs, gaps)) > height:
                            assert any(signed_root(gap) % 3 == 0 for gap in gaps)
                            count += 1
    return count


def main():
    capacities, hosts = exact_intervals(90)
    fixture_count = 0
    edges_checked = 0
    triangles = 0
    for width in range(8, 88):
        for height in (3, 39, 75):
            if width + height > 90:
                continue
            points = hosts[width]
            phases = range(3, height + 1, 36)
            deficit = capacities[width + height] - capacities[width]
            labelled_edges = {}
            discarded = dict.fromkeys((0, 1, 3), 0)
            for shift in phases:
                graph = phase_graph(points, shift)
                matching = maximum_matching(graph)
                assert len(matching) >= len(points) - deficit
                for x, targets in graph.items():
                    for y in targets:
                        assert x != y and (y, x) not in labelled_edges
                        labelled_edges.setdefault((x, y), []).append(shift)
                        edges_checked += 1
                        root = signed_root(y + shift - x)
                        for cutoff in discarded:
                            discarded[cutoff] += root <= cutoff
            for cutoff, count in discarded.items():
                assert count <= len(points) * (2 * cutoff + 1) * capacities[height + 1]
            triangles += deep_triangles(labelled_edges, height)
            fixture_count += 1

    seed = {0, 3, 5, 8, 10, 22, 27, 29, 32, 34, 37, 40, 42}
    cycle = (34, 40, 37)
    assert len(seed) == capacities[43] == capacities[46] == 13
    graph = phase_graph(seed, 3)
    assert all(y in graph[x] for x, y in zip(cycle, cycle[1:] + cycle[:1]))
    remaining = {x: targets.difference(cycle) for x, targets in graph.items() if x not in cycle}
    assert len(maximum_matching(remaining)) + len(cycle) == len(seed)
    deep_seed = (0, 33, 199)
    assert all(signed_root(y - x) is None for x, y in combinations(deep_seed, 2))
    deep_edges = {(a, b): [3] for a, b in zip(deep_seed, deep_seed[1:] + deep_seed[:1])}
    assert deep_triangles(deep_edges, 3) == 1
    print(f"{fixture_count} exact seeds and phase menus, {edges_checked} actual edges")
    print(f"{triangles} deep directed triangles in the sweep and two explicit boundary examples")


if __name__ == "__main__":
    main()
