"""Certify the two different optimal row choices in the width-137 prime table."""

from functools import cache
from itertools import combinations
from math import isqrt

from check_prime_product_graph import direct_edges, edges_from_rows, primes_three_mod_four


@cache
def smallest_cover(edges):
    if not edges:
        return ()
    options = []
    for vertex in edges[0]:
        remaining = tuple(edge for edge in edges if vertex not in edge)
        options.append((vertex,) + smallest_cover(remaining))
    return min(options, key=len)


@cache
def largest_matching(edges):
    if not edges:
        return ()
    first = edges[0]
    disjoint = tuple(edge for edge in edges[1:] if not set(edge).intersection(first))
    return max((largest_matching(edges[1:]), (first,) + largest_matching(disjoint)), key=len)


def check_conflict_objectives():
    width = 137
    rows = primes_three_mod_four(10 * width, 11 * width)
    cols = primes_three_mod_four(13 * width, 14 * width)
    assert (len(rows), len(cols)) == (11, 10)
    all_edges = sorted(direct_edges(rows, cols))
    score = {}
    for omitted in rows:
        cells = {(p, q) for p in rows if p != omitted for q in cols}
        edges = tuple(edge for edge in all_edges if all(v in cells for v in edge))
        cover = set(smallest_cover(edges))
        matching = largest_matching(edges)
        # Feasible cover and equally large disjoint set of edges certify optimality.
        assert all(cover.intersection(edge) for edge in edges)
        assert all(edge in edges for edge in matching)
        assert len({v for edge in matching for v in edge}) == 2 * len(matching)
        assert len(cover) == len(matching)
        products = sorted(p * q for p, q in cells - cover)
        assert all(isqrt(b - a) ** 2 != b - a for a, b in combinations(products, 2))
        score[omitted] = (len(edges), len(products))
        print(f"omit {omitted}: {len(edges):2} conflicts, {len(products)} compatible cells")
    fewest = min(e for e, _ in score.values())
    largest = max(s for _, s in score.values())
    assert [r for r, (e, _) in score.items() if e == fewest] == [1499]
    assert [r for r, (_, s) in score.items() if s == largest] == [1427]
    assert score[1499] == (12, 89) and score[1427] == (13, 90)


def check_square_parallelograms():
    width = 1600
    rows = primes_three_mod_four(10 * width, 11 * width)
    cols = primes_three_mod_four(13 * width, 14 * width)
    products = {p * q for p in rows for q in cols}
    starts = {}
    edges = edges_from_rows(rows, cols, isqrt(24 * width * width))
    for (p, q), (r, s) in edges:
        a, b = sorted((p * q, r * s))
        root = isqrt(b - a)
        assert root * root == b - a
        starts.setdefault(root, []).append(a)
    boxes = set()
    for h, xs in starts.items():
        for a, b in combinations(sorted(xs), 2):
            k = isqrt(b - a)
            if k > h and k * k == b - a:
                assert {a, a + h*h, b, b + h*h} <= products
                boxes.add((a, h, k))
    assert len(edges) == 10700 and len(boxes) == 7
    assert (340063093, 4326, 4720) in boxes
    print(f"width {width}: {len(edges)} square edges, {len(boxes)} square-step parallelograms")


if __name__ == "__main__":
    check_conflict_objectives()
    check_square_parallelograms()
