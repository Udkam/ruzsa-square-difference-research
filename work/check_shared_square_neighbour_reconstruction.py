"""Exact finite checks for labelled square-neighbour intersections."""

from collections import Counter
from functools import cache
from itertools import combinations
from math import isqrt
from random import Random

from check_wide_exchange_paths import maximum_independent


def subsets(items, maximum=None):
    items = tuple(items)
    if maximum is None:
        maximum = len(items)
    for size in range(maximum + 1):
        for subset in combinations(items, size):
            yield frozenset(subset)


def square(n):
    return n > 0 and isqrt(n) ** 2 == n


def independent(items):
    return all(not square(abs(y - z)) for y, z in combinations(items, 2))


def sample_graph(old, exterior):
    return [{a for a in old if square(y - a)} for y in exterior]


def patterns(graph):
    old = set().union(*graph)
    return Counter(frozenset(i for i, neighbours in enumerate(graph) if a in neighbours)
                   for a in old)


def moment(graph, points):
    return len(set.intersection(*(graph[i] for i in points)))


def gains(graph):
    return max(len(points) - len(set().union(*(graph[i] for i in points)))
               for points in subsets(range(len(graph))))


def reconstruct_anchored(graph, i):
    coordinates = frozenset(range(len(graph)))
    anchors = tuple(map(frozenset, combinations(coordinates, i)))
    capacity = max(moment(graph, anchor) for anchor in anchors)
    maximum = i + capacity.bit_length() if capacity else i - 1

    @cache
    def query(points):
        assert 1 <= len(points) <= maximum
        return moment(graph, points)

    weights = Counter()
    if capacity:
        for anchor in anchors:
            found = Counter()

            def conditional(positive, negative):
                total = sum((-1) ** len(part) * query(positive | part)
                            for part in subsets(negative))
                return total - sum(n for p, n in found.items()
                                   if positive <= p and not p & negative)

            while conditional(anchor, frozenset()):
                positive, negative = anchor, frozenset()
                while True:
                    mass = conditional(positive, negative)
                    ones = set(positive)
                    for j in sorted(coordinates - positive - negative):
                        branch = conditional(positive | {j}, negative)
                        if 0 < branch < mass:
                            if 2 * branch <= mass:
                                positive = positive | {j}
                            else:
                                negative = negative | {j}
                            break
                        if branch == mass:
                            ones.add(j)
                    else:
                        found[frozenset(ones)] = mass
                        break
            for p, n in found.items():
                assert p not in weights or weights[p] == n
                weights[p] = n
    for size in range(i - 1, 0, -1):
        for p in map(frozenset, combinations(coordinates, size)):
            n = query(p) - sum(v for q, v in weights.items() if p < q)
            if n:
                weights[p] = n
    assert weights == patterns(graph)


def integer_examples():
    cases = [
        (29, (0, 6, 8, 11, 13, 18, 21, 23, 26, 28),
         ((29, 77, 49, 64), (29, 77, 49, 62)), (1, 0), 2),
        (34, (0, 2, 7, 10, 15, 17, 20, 22, 28, 30),
         ((34, 37, 40, 42, 45, 47), (34, 37, 39, 42, 44, 47)), (0, 2), 1),
    ]
    for length, old, exteriors, expected, order in cases:
        assert independent(old) and maximum_independent(range(length)) == len(old)
        graphs = []
        for exterior, gain in zip(exteriors, expected):
            assert independent(exterior)
            graph = sample_graph(old, exterior)
            for i in range(1, len(exterior) + 1):
                reconstruct_anchored(graph, i)
            assert gains(graph) == gain
            graphs.append(graph)
        for q in subsets(range(len(graphs[0])), order):
            if q:
                assert moment(graphs[0], q) == moment(graphs[1], q)
        if length == 29:
            assert [moment(g, (0, 2, 3)) for g in graphs] == [0, 1]


def parity_trades():
    for r in range(1, 7):
        coords = tuple(range(r + 1))
        odd = [p for p in subsets(coords) if len(p) % 2]
        even = set(subsets(coords)) - set(odd)
        labels = [min(p) for p in odd]
        assert len(odd) == len(even) == 2 ** r
        odd_graph = [{p for p in odd if j in p} for j in coords]
        even_graph = [{p for p in even if j in p} for j in coords]
        for q in subsets(coords, r):
            if q:
                assert moment(odd_graph, q) == moment(even_graph, q)
        for j, p in zip(labels, odd):
            assert p in odd_graph[j]
        assert len(set.union(*(even_graph[j] for j in labels))) == 2 ** r - 1
        for g in (odd_graph, even_graph):
            for i in (1, 2):
                reconstruct_anchored(g, i)


def triangular_recover(length, width, old):
    end = length + width
    bound = 1 + isqrt(end - 1)
    assert width >= 6 * bound + 3
    start = length + 2 * bound + 1

    @cache
    def neighbours(y):
        return {a for a in old if square(y - a)}

    queries = 0
    recovered = {}
    for y in range(start, start + 2 * bound + 1):
        bits = [0]
        for r in range(1, bound + 1):
            delta = 2 * r + 1
            if square(delta):
                delta = -(2 * r - 1)
            z = y + delta
            assert length <= z <= length + 6 * bound + 2 < end
            assert not square(abs(z - y))
            value = len(neighbours(y) & neighbours(z))
            queries += 1
            for u in range(1, r):
                if square(delta + u ** 2):
                    value -= bits[u]
            assert value in (0, 1)
            bits.append(value)
            a = y - r ** 2
            if 0 <= a < length:
                assert a not in recovered or recovered[a] == value
                recovered[a] = value
            else:
                assert value == 0
    assert len(recovered) == length
    assert {a for a, value in recovered.items() if value} == old
    assert queries == (2 * bound + 1) * bound
    compact = {}
    used = set()
    for a in reversed(range(length)):
        r = 1 + isqrt(start - a - 1)
        y = a + r ** 2
        delta = 2 * r + 1 if not square(2 * r + 1) else -(2 * r - 1)
        z = y + delta
        pair = tuple(sorted((y, z)))
        assert pair not in used
        used.add(pair)
        value = len(neighbours(y) & neighbours(z))
        for u in range(1, r):
            if square(delta + u ** 2):
                value -= compact.get(y - u ** 2, 0)
        compact[a] = value
    assert len(used) == length and compact == recovered
    return queries


def lower_width_witnesses(length):
    r = isqrt(length - 1)
    y = length + 2 * r - 4
    width = 4 * r - 5
    a, b = y - r ** 2, y - (r - 1) ** 2
    assert 0 <= a < b < length

    def exterior_roots(a, h):
        first = isqrt(length - 1 - a) + 1
        last = isqrt(length + h - 1 - a)
        return {a + u * u for u in range(first, last + 1)}

    assert exterior_roots(a, width) == exterior_roots(b, width) == {y}
    bound = isqrt(2 * isqrt(length - 1) + 3) - 28
    k = 15 + 26 * ((bound - 15) // 26)
    assert k >= 15
    d1, d2, d3 = ds = [s ** 2 for s in (k, k + 26, k + 4)]
    roots = [(d - 3) // 2 for d in ds]
    rows = [(0, 0), (d1 - d2, 1), (d1 - d2, 2), (d3 - d2, 0),
            (d3 - d2, 1), (0, 2)]
    x = length + min(2 * roots[i] - s for s, i in rows)
    h = min(x + s - length + 4 * roots[i] + 8 for s, i in rows)
    old = [x + s - (roots[i] + 1) ** 2 for s, i in rows]
    assert len(set(old)) == 6 and all(0 <= a < length for a in old)
    assert independent(old[::2]) and independent(old[1::2])
    assert [(a - x) % 13 for a in old] == [1, 1, 9, 7, 7, 9]
    marginals = [Counter(), Counter()]
    for j, (s, i) in enumerate(rows):
        pair = exterior_roots(old[j], h)
        assert pair == {x + s, x + s + ds[i]}
        assert square(max(pair) - min(pair))
        marginals[j % 2].update(pair)
    assert marginals[0] == marginals[1]
    assert list(marginals[0].values()) == [1] * 6
    return h


def legal_costs_from_pairs(length, width, old):
    exterior = tuple(range(length, length + width))
    supports = [{y for y in exterior if square(y - a)} for a in range(length)]
    graph = {y: {a for a in old if y in supports[a]} for y in exterior}
    recovered = {}
    for a in reversed(range(length)):
        if all(square(z - y) for y, z in combinations(sorted(supports[a]), 2)):
            continue
        roots = [isqrt(y - a) for y in sorted(supports[a])]
        r = next(u for u, v in zip(roots, roots[1:])
                 if v == u + 1 and not square(2 * u + 1))
        y, z = a + r ** 2, a + (r + 1) ** 2
        shared = len(graph[y] & graph[z])
        for u in range(1, r):
            other = y - u ** 2
            if other < length and square(z - y + u ** 2):
                shared -= recovered[other]
        assert shared == int(a in old)
        recovered[a] = shared
    checks = 0
    for b in subsets(exterior):
        if not independent(b):
            continue
        predicted = sum(len(graph[y]) for y in b)
        predicted -= sum(weight * max(0, len(b & supports[a]) - 1)
                         for a, weight in recovered.items())
        assert predicted == len(set.union(set(), *(graph[y] for y in b)))
        if len(b) >= 2:
            predicted_common = sum(value for a, value in recovered.items()
                                   if b <= supports[a])
            assert predicted_common == len(set.intersection(*(graph[y] for y in b)))
        checks += 1
    return checks


def invisible_count(length, width):
    exact = 0
    for a in range(length):
        first = isqrt(length - 1 - a) + 1
        last = isqrt(length + width - 1 - a)
        exact += last < first + 1 or last == first + 1 and square(2 * first + 1)
    total = 0
    largest = isqrt(2 * isqrt(length - 1) + 3)
    for k in range(3, largest + 1, 2):
        r = (k ** 2 - 3) // 2
        total += max(0, 1 + min(length - 1 - r ** 2, 6 * r + 8 - width))
    assert total == exact


def exact_pair_threshold(length):
    largest = isqrt(2 * isqrt(length - 1) + 3)
    k_star = largest if largest % 2 else largest - 1

    def unseen_edges(width):
        assert width > 4 * isqrt(length) + 12
        for k in range(3, k_star + 1, 2):
            r = (k ** 2 - 3) // 2
            for t in range(1 + min(length - 1 - r ** 2, 6 * r + 8 - width)):
                y = length + 2 * r - t
                yield (y, y + k ** 2)

    assert not list(unseen_edges(3 * k_star ** 2))
    assert len(list(unseen_edges(3 * k_star ** 2 - 1))) == 1
    edges = list(unseen_edges(3 * (k_star - 4) ** 2))
    assert len(edges) == len(set(edges))
    assert {z - y for y, z in edges} <= {k_star ** 2, (k_star - 2) ** 2}
    graph = {}
    for y, z in edges:
        graph.setdefault(y, set()).add(z)
        graph.setdefault(z, set()).add(y)
    leaves = [v for v in graph if len(graph[v]) == 1]
    removed = 0
    while leaves:
        y = leaves.pop()
        if len(graph[y]) == 1:
            z = graph[y].pop()
            graph[z].remove(y)
            removed += 1
            if len(graph[z]) == 1:
                leaves.append(z)
    assert removed == len(edges)


def main():
    integer_examples()
    parity_trades()
    rng = Random(251126)
    arbitrary_graphs = 0
    for n in range(2, 9):
        for _ in range(10):
            graph = [{a for a in range(19) if rng.randrange(4) == 0}
                     for _ in range(n)]
            for i in range(1, n + 1):
                reconstruct_anchored(graph, i)
                arbitrary_graphs += 1
    hosts = total_queries = 0
    for length in range(1, 8):
        for old in subsets(range(length)):
            total_queries += triangular_recover(length, 80, set(old))
            hosts += 1
    for length, width in ((29, 110), (34, 110), (124, 160), (256, 185)):
        for _ in range(20):
            old = {a for a in range(length) if rng.randrange(4) == 0}
            total_queries += triangular_recover(length, width, old)
            hosts += 1
    print(f"exact integer fixtures: 2, parity trade sizes: 6, "
          f"random graph/anchor comparisons: {arbitrary_graphs}")
    print(f"full-window triangular reconstructions: {hosts}, "
          f"successful named pair queries: {total_queries}, "
          f"additional square matrices of full rank: {hosts}")
    for exponent in (15, 16, 18, 20, 24, 28, 32, 40, 64):
        length = 10 ** exponent + 73
        h = lower_width_witnesses(length)
        assert h <= 6 * isqrt(length)
    print("sharp-width singleton and six-cycle witnesses: 9 lengths, "
          "largest length 10^64+73")
    checks = 0
    for length in range(1, 17):
        old = {a for a in range(length) if rng.randrange(2)}
        for width in range(1, 13):
            checks += legal_costs_from_pairs(length, width, old)
    print(f"arbitrary-width legal union costs and higher moments: {checks}")
    for length in (10_000, 19_814, 51_333, 111_111, 221_819):
        for tenths in (43, 47, 51, 55, 59):
            invisible_count(length, isqrt(length * tenths ** 2) // 10)
    print("exact invisible-position count: 25 width/length pairs")
    for length in (10 ** 8, 10 ** 9 + 73, 10 ** 10 + 31, 10 ** 11 + 221,
                   10 ** 12, 10 ** 13 + 41, 10 ** 14 + 83):
        exact_pair_threshold(length)
    print("exact pair-only threshold and two-edge-length forest: 7 lengths")


if __name__ == "__main__":
    main()
