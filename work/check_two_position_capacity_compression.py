"""Check the endpoint path formula and the strict 38-to-32 example."""

from collections import defaultdict, deque
from itertools import combinations, product
from math import isqrt
from pathlib import Path
from runpy import run_path


def is_square(value):
    return isqrt(value) ** 2 == value


def arcs(points, shift):
    for first, second in combinations(range(len(points)), 2):
        distance = points[second] - points[first]
        if is_square(abs(distance - shift)):
            yield second, first
        if is_square(distance + shift):
            yield first, second


def endpoint_cut(points, width, shift):
    count = len(points)
    source, sink = 2 * count, 2 * count + 1
    residual = [defaultdict(int) for _ in range(2 * count + 2)]
    unlimited = count + 1

    def add_edge(first, second, capacity):
        residual[first][second] += capacity
        residual[second][first] += 0

    for index, point in enumerate(points):
        enter, leave = 2 * index, 2 * index + 1
        add_edge(enter, leave, 1)
        if point >= width - shift:
            add_edge(source, enter, unlimited)
        if point < shift:
            add_edge(leave, sink, unlimited)
    for first, second in arcs(points, shift):
        add_edge(2 * first + 1, 2 * second, unlimited)

    value = 0
    while True:
        parent = {source: source}
        frontier = deque([source])
        while frontier and sink not in parent:
            first = frontier.popleft()
            for second, capacity in residual[first].items():
                if capacity > 0 and second not in parent:
                    parent[second] = first
                    frontier.append(second)
        if sink not in parent:
            return value
        second = sink
        while second != source:
            first = parent[second]
            residual[first][second] -= 1
            residual[second][first] += 1
            second = first
        value += 1


def brute_compression(points, width, shift):
    choices = []
    for point in points:
        positions = [None, point, point - shift]
        choices.append(
            [position for position in positions
             if position is None or 0 <= position < width - shift]
        )
    best = 0
    for proposal in product(*choices):
        retained = [position for position in proposal if position is not None]
        if all(not is_square(abs(first - second))
               for first, second in combinations(retained, 2)):
            best = max(best, len(retained))
    return best


def reachable(vertices, edges, start, end):
    reached = {start}
    frontier = [start]
    while frontier:
        point = frontier.pop()
        for target in vertices:
            if (point, target) in edges and target not in reached:
                reached.add(target)
                frontier.append(target)
    return end in reached


def main():
    search = run_path(
        str(Path(__file__).with_name("check_first_square_capacity_increment.py"))
    )
    _, cliques, exists = search["clique_search"](38)
    for width, capacity in ((32, 10), (35, 11), (38, 12)):
        available = (1 << width) - 1
        assert exists(available, capacity)
        assert not exists(available, capacity + 1)

    extrema = [
        tuple(index for index in range(38) if mask & (1 << index))
        for mask in cliques((1 << 38) - 1, 12)
    ]
    assert len(extrema) == 6
    paths = ((32, 10, 0), (34, 3), (37, 27, 5))
    for points in extrema:
        assert tuple(point for point in points if point >= 32) == (32, 34, 37)
        edges = {(points[first], points[second]) for first, second in arcs(points, 6)}
        for path in paths:
            assert path[0] >= 32 and path[-1] < 6
            assert all(edge in edges for edge in zip(path, path[1:]))
        assert endpoint_cut(points, 38, 6) == 3

    points = (0, 6, 11, 14, 19, 21, 24, 26, 29, 32, 34)
    assert all(not is_square(second - first)
               for first, second in combinations(points, 2))
    edges = {(points[first], points[second]) for first, second in arcs(points, 1)}
    assert reachable(points, edges, 34, 0)
    assert not reachable(points, {edge for edge in edges if edge[0] > edge[1]}, 34, 0)

    checks = 0
    for width in range(2, 11):
        for mask in range(1 << width):
            points = tuple(index for index in range(width) if mask & (1 << index))
            if any(is_square(second - first)
                   for first, second in combinations(points, 2)):
                continue
            for shift in range(1, width):
                assert (len(points) - endpoint_cut(points, width, shift)
                        == brute_compression(points, width, shift))
                checks += 1
    print(f"{checks} assignment/flow comparisons, six strict extrema, one direction test")


if __name__ == "__main__":
    main()
