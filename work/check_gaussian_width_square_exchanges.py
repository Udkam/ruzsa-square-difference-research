from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import hypot, isqrt, sqrt
from random import Random


def square_edge(x, y):
    distance = abs(x - y)
    return distance > 0 and isqrt(distance) ** 2 == distance


def width(points):
    """Gaussian mean width in the plane, with a unit segment of width one."""
    vertices = sorted({(0, 0), *points})
    if len(vertices) < 2:
        return 0.0

    def half_hull(items):
        hull = []
        for point in items:
            while len(hull) >= 2:
                a, b = hull[-2:]
                cross = (b[0] - a[0]) * (point[1] - a[1]) - (b[1] - a[1]) * (point[0] - a[0])
                if cross > 0:
                    break
                hull.pop()
            hull.append(point)
        return hull

    hull = half_hull(vertices)[:-1] + half_hull(reversed(vertices))[:-1]
    return sum(hypot(a[0] - b[0], a[1] - b[1]) for a, b in zip(hull, hull[1:] + hull[:1])) / 2


def pair_cost(u, v):
    return (hypot(*u) + hypot(*v) - hypot(u[0] - v[0], u[1] - v[1])) / 2


def certificate(old, vectors):
    outer_width = width(vectors.values())
    if outer_width == 0:
        return 0.0
    reward = sum(hypot(*v) for v in vectors.values())
    price = sum(width(v for y, v in vectors.items() if square_edge(a, y)) for a in old)
    penalty = sum(pair_cost(vectors[y], vectors[z]) for y, z in combinations(vectors, 2) if square_edge(y, z))
    return (reward - price - penalty) / outer_width


def optimum(old, outer):
    best = (0, ())
    for size in range(1, len(outer) + 1):
        for selected in combinations(outer, size):
            if any(square_edge(y, z) for y, z in combinations(selected, 2)):
                continue
            cost = sum(any(square_edge(a, y) for y in selected) for a in old)
            if size - cost > best[0]:
                best = (size - cost, selected)
    return best


def check_certificates(random):
    trials = 0
    for length in range(4, 17):
        for outer_length in range(1, 11):
            old = []
            order = list(range(length))
            random.shuffle(order)
            for point in order:
                if all(not square_edge(point, a) for a in old) and random.randrange(4):
                    old.append(point)
            outer = list(range(length, length + outer_length))
            best, selected = optimum(old, outer)
            witnesses = {point: (1, 0) if point in selected else (0, 0) for point in outer}
            assert abs(best - certificate(old, witnesses)) < 1e-9
            for _ in range(10):
                vectors = {point: (random.randint(-5, 5), random.randint(-5, 5)) for point in outer}
                for u, v in combinations(vectors.values(), 2):
                    assert abs(hypot(*u) + hypot(*v) - width((u, v)) - pair_cost(u, v)) < 1e-9
                assert certificate(old, vectors) <= best + 1e-9
                trials += 1
    return trials


def check_square_triangles(random):
    count = 0
    for length in (50, 128, 256, 1000, 2048):
        edges = Counter()
        vectors = [(random.randint(-15, 15), random.randint(-15, 15)) for _ in range(length)]
        for b in range(length // 2):
            for s in range(1, isqrt(length // 50) + 1):
                triangle = (b, b + 9 * s**2, b + 25 * s**2)
                triangle_edges = list(combinations(triangle, 2))
                assert all(z < length and square_edge(y, z) for y, z in triangle_edges)
                edges.update(triangle_edges)
                cost = sum(pair_cost(vectors[y], vectors[z]) for y, z in triangle_edges)
                assert cost + 1e-9 >= (3 - 3 * sqrt(3) / 2) * min(hypot(*vectors[y]) for y in triangle)
                count += 1
        assert max(edges.values()) <= 3
    return count


def check_fractional_hull_gap():
    length = 10
    old = {2, 4, 7, 9}
    outer = set(range(length)) - old
    assert optimum((), range(length))[0] == len(old)
    assert optimum(old, sorted(outer))[0] == 0
    appearances = Counter()
    for shift in range(1 - length, length):
        selected = {a + shift for a in old} & outer
        assert all(not square_edge(y, z) for y, z in combinations(selected, 2))
        appearances.update(selected)
    assert appearances == Counter(dict.fromkeys(outer, len(old)))
    touched = sum(any(square_edge(a, y) for y in outer) for a in old)
    return Fraction(len(old) * (len(outer) - touched), 2 * length - 1)


if __name__ == "__main__":
    random = Random(20261126)
    certificates = check_certificates(random)
    triangles = check_square_triangles(random)
    gap = check_fractional_hull_gap()
    assert gap == Fraction(8, 19)
    print(f"Checked {certificates} planar certificates and {triangles} integer square triangles.")
    print(f"Verified exact exterior-hull relaxation gap: {gap}.")
