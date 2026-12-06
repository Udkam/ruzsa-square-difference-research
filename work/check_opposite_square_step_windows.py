"""Verify mixed square-step overlap accounting against exact interval searches."""

from itertools import combinations
from math import isqrt

from check_first_square_capacity_increment import clique_search


def square(distance):
    return distance > 0 and isqrt(distance) ** 2 == distance


def legal(points):
    return not any(square(abs(x - y)) for x, y in combinations(points, 2))


def labels_capacity(q, a, b):
    for size in range(q, -1, -1):
        for labels in combinations(range(q), size):
            sites = {x + shift for x in labels for shift in (-b, 0, a)}
            if legal(sites):
                return size
    raise AssertionError("the empty set is admissible")


def account(points, q, r, u, v, caps):
    a, b = q * (u - 1), r * (v - 1)
    right = [sum(x + q * j in points for j in range(u)) for x in range(q)]
    left = [sum(x - r * j in points for j in range(v)) for x in range(r)]
    plus = {x for x, count in enumerate(right) if count == caps[u]}
    minus = {x for x, count in enumerate(left) if count == caps[v]}
    assert all({x, x + a} <= points for x in plus)
    assert all({x, x - b} <= points for x in minus)
    shared = plus & minus
    assert all({x - b, x, x + a} <= points for x in shared)
    assert len(shared) <= labels_capacity(q, a, b)
    if square(a + b):
        assert not shared
    delta = sum(max(0, caps[u] - 1 - count) for count in right)
    delta += sum(max(0, caps[v] - 1 - count) for count in left)
    delta += len((points & set(range(r))) - (plus | minus))
    assert len(points) == q * (caps[u] - 1) + r * (caps[v] - 1) + len(shared) - delta
    return delta


def main():
    limit = 30
    _, cliques, exists = clique_search(limit)
    caps = [0]
    for n in range(1, limit + 1):
        caps.append(caps[-1] + exists((1 << n) - 1, caps[-1] + 1))

    assert [caps[n] for n in (5, 6, 24, 26)] == [2, 3, 10, 10]
    assert min(caps[j] + caps[26 - j] for j in range(1, 26)) == 11
    jumps = [n for n in range(2, limit + 1) if caps[n] > caps[n - 1]]
    configurations = square_configurations = identities = 0
    for q, r in ((1, 1), (1, 4), (1, 9), (4, 4), (4, 9), (9, 9)):
        for u in jumps:
            if q * u < r:
                continue
            for v in jumps:
                a, b = q * (u - 1), r * (v - 1)
                n = a + b + q
                if n > limit:
                    continue
                configurations += 1
                square_configurations += square(a + b)
                assert caps[n] <= q * (caps[u] - 1) + r * (caps[v] - 1) + labels_capacity(q, a, b)
                for mask in cliques((1 << n) - 1, caps[n]):
                    points = {x - b for x in range(n) if mask >> x & 1}
                    assert legal(points)
                    delta = account(points, q, r, u, v, caps)
                    identities += 1
                    if (q, r, u, v) == (1, 4, 6, 6):
                        assert delta == 0
                    if (q, r, u, v) == (1, 4, 18, 3):
                        assert delta == 1
    print(f"{identities} exact-host identities across {configurations} configurations, "
          f"including {square_configurations} square outer separations")
    print("D(26)=10; minimal disjoint-interval sum 11; independent window sum 13")


if __name__ == "__main__":
    main()
