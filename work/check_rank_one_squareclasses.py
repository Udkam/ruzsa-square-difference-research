"""Exact finite witness for the integer graph of two-square differences."""

from collections import deque
from itertools import combinations, product
from math import isqrt


def is_square(n):
    return n > 0 and isqrt(n) ** 2 == n


def upper_rank_one(dimension):
    edges = list(combinations(range(dimension), 2))
    result = set()
    for v in product((-1, 0, 1), repeat=dimension):
        if not any(v):
            continue
        b = tuple(z*z for z in v) + tuple(v[i]*v[j] for i, j in edges)
        result.add(b)
        result.add(tuple(-z for z in b))
    return result


def witness(coordinates):
    dimension = len(coordinates)
    weights = tuple(x*x for x in coordinates) + tuple(
        2*x*y for x, y in combinations(coordinates, 2)
    )
    expected = upper_rank_one(dimension)
    for b in product((-1, 0, 1), repeat=len(weights)):
        if not any(b):
            continue
        value = abs(sum(a*w for a, w in zip(b, weights)))
        if value == 0 or is_square(2*value) or is_square(value) != (b in expected):
            return None
    return weights


def check_graph(coordinates):
    weights = witness(coordinates)
    assert weights is not None
    vertices = list(product((0, 1), repeat=len(weights)))
    points = [2*sum(bit*w for bit, w in zip(v, weights)) for v in vertices]
    edges = {i: [] for i in range(len(vertices))}
    for i, j in combinations(range(len(vertices)), 2):
        diff = abs(points[i]-points[j])
        assert not is_square(diff)
        if diff % 2 == 0 and is_square(diff // 2):
            edges[i].append(j)
            edges[j].append(i)
            assert sum(vertices[i][:3]) != sum(vertices[j][:3])
    color = {}
    bipartite = True
    for i in edges:
        if i in color:
            continue
        color[i] = 0
        todo = deque([i])
        while todo:
            v = todo.popleft()
            for w in edges[v]:
                if w not in color:
                    color[w] = 1-color[v]
                    todo.append(w)
                elif color[w] == color[v]:
                    bipartite = False
    assert not bipartite
    return (len(points), sum(map(len,edges.values()))//2, max(points)+1)


if __name__ == "__main__":
    coordinates = (68, 103, 110)
    result = check_graph(coordinates)
    assert result == (64, 148, 157923)
    print("Vertices, double-square edges, width:", result)
    print("All 728 nonzero difference matrices and 2016 unordered pairs checked.")

