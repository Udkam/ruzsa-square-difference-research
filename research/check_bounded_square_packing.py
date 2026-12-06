"""Exact port-graph matching counts for small two-coordinate square-difference graphs."""

from collections import Counter
from functools import cache
from itertools import combinations, product
from math import isqrt

from square_block_experiment import extremizers


def matching_solver(adj):
    """Use minimum-degree branching on subgraphs of this particular small graph."""
    @cache
    def size(active):
        bits = active
        best_degree = len(adj) + 1
        while bits:
            bit = bits & -bits
            bits ^= bit
            neighbors = adj[bit.bit_length()-1] & active
            degree = neighbors.bit_count()
            if degree == 0:
                return size(active ^ bit)
            if degree < best_degree:
                best_degree, pivot, choices = degree, bit, neighbors
        if not active:
            return 0
        # Some maximum matching saturates any chosen nonisolated vertex.
        best = 0
        while choices:
            partner = choices & -choices
            choices ^= partner
            best = max(best, 1 + size(active ^ pivot ^ partner))
            if best == active.bit_count() // 2:
                break
        return best
    return size


def components(adj, active):
    while active:
        reached = frontier = active & -active
        while frontier:
            bit = frontier & -frontier
            frontier ^= bit
            new = adj[bit.bit_length()-1] & active & ~reached
            reached |= new
            frontier |= new
        active ^= reached
        yield reached


def profile(low, high, root, cap, certify=False, local_core=False):
    cells = list(product(low, high))
    positions = [x + root*root*y for x, y in cells]
    if local_core:
        # For the tested primes 3 mod 4, each distinct neighbor high label
        # has a different low representative. The local count is exact.
        assert root % 4 == 3 and root*root > 4*(max(high)+1)
        while True:
            keep = []
            for i in range(len(cells)):
                seen = {c[1] for j, c in enumerate(cells) if j != i and
                        isqrt(abs(positions[i]-positions[j]))**2 == abs(positions[i]-positions[j])}
                if len(seen) >= cap:
                    keep.append(i)
            if len(keep) == len(cells):
                break
            cells = [cells[i] for i in keep]
            positions = [positions[i] for i in keep]
    ports = [dict() for _ in cells]
    adj = []

    def node():
        adj.append(0)
        return len(adj)-1

    def port(i, y):
        if y not in ports[i]:
            ports[i][y] = node()
        return ports[i][y]

    def edge(i, j):
        adj[i] |= 1 << j
        adj[j] |= 1 << i

    for i, j in combinations(range(len(cells)), 2):
        diff = abs(positions[i]-positions[j])
        if isqrt(diff)**2 == diff:
            assert diff and cells[i][0] != cells[j][0] and cells[i][1] != cells[j][1]
            edge(port(i, cells[j][1]), port(j, cells[i][1]))
    deficits = sum(max(0, cap-len(v)) for v in ports)
    dummies = 0
    for group in ports:
        for _ in range(max(0, len(group)-cap)):
            dummy = node()
            dummies += 1
            for target in group.values():
                edge(dummy, target)
    all_nodes = (1 << len(adj))-1
    matching = matching_solver(adj)
    parts = list(components(adj, all_nodes))
    opt = sum(matching(c) for c in parts)
    packing = opt-dummies
    assert cap*len(cells)-2*packing == deficits + len(adj)-2*opt
    if certify:
        # Recover a Tutte barrier by the Gallai-Edmonds decomposition and
        # directly verify the odd-component equality on the remaining graph.
        exposed = 0
        for comp in parts:
            best = matching(comp)
            for i in range(len(adj)):
                if comp & (1 << i) and matching(comp ^ (1 << i)) == best:
                    exposed |= 1 << i
        barrier = 0
        for i in range(len(adj)):
            if exposed & (1 << i):
                barrier |= adj[i]
        barrier &= ~exposed
        odd = sum(c.bit_count() % 2 for c in components(adj, all_nodes ^ barrier))
        assert odd-barrier.bit_count() == len(adj)-2*opt
        print("certificate", {"low": low, "high": high, "q": root, "T": cap,
              "cells": len(cells), "ports_plus_dummies": len(adj), "dummies": dummies,
              "packing": packing, "local_deficit": deficits, "barrier": barrier.bit_count(),
              "odd": odd, "barrier_ids": [i for i in range(len(adj)) if barrier & (1 << i)]})
    matching.cache_clear()
    return packing, deficits, len(adj)-2*opt


def verify_two_maximal_matchings():
    low = (0, 3, 5, 8, 10, 13, 15, 18, 20, 23)
    high = (0, 3, 5, 8)
    assert low in extremizers(25) and high in extremizers(9)
    cells = {x + 49 * y for x, y in product(low, high)}
    shared = [
        (0, 400), (245, 20), (150, 250), (395, 170),
        (5, 405), (152, 8), (397, 253), (155, 255),
        (10, 410), (157, 13), (402, 258), (160, 260),
        (15, 415), (162, 18), (407, 263), (165, 265),
    ]
    completions = [
        ([(147, 3), (392, 248), (167, 23), (412, 268)], set()),
        ([(248, 167), (147, 268)], {3, 23, 392, 412}),
    ]
    for extra, free in completions:
        edges = shared + extra
        used = {x for pair in edges for x in pair}
        assert len(used) == 2 * len(edges) and used <= cells
        assert all(isqrt(abs(x-y)) ** 2 == abs(x-y) for x, y in edges)
        assert cells - used == free
        assert all(isqrt(abs(x-y)) ** 2 != abs(x-y)
                   for x, y in combinations(free, 2))
    print((25, 9, 7, 1), "two inclusion-maximal matching sizes", [20, 18])

    low = (0, 2, 5, 7, 10, 12, 15, 17, 20, 22)
    high = (0, 2, 5, 8)
    assert low in extremizers(25) and high in extremizers(9)
    cells = {x + 49 * y for x, y in product(low, high)}
    edges = [
        (247, 103), (245, 20), (394, 105), (399, 110),
        (402, 113), (404, 115), (407, 118), (98, 17),
        (397, 108), (409, 265), (0, 100), (12, 412),
    ]
    used = {x for pair in edges for x in pair}
    assert len(used) == 24 and used <= cells
    assert all(isqrt(abs(x-y)) ** 2 == abs(x-y) for x, y in edges)
    free = cells - used
    assert len(free) == 16 and all(isqrt(abs(x-y)) ** 2 != abs(x-y)
                                   for x, y in combinations(free, 2))
    assert profile(low, high, 7, 1)[0] == 19
    print((25, 9, 7, 1), "unmatched vertices for the two choices", [2, 16])


if __name__ == "__main__":
    verify_two_maximal_matchings()
    for n, k, q, t in ((25, 8, 7, 2), (25, 10, 7, 2), (25, 12, 7, 2)):
        results = Counter()
        for low, high in product(extremizers(n), extremizers(k)):
            results[profile(low, high, q, t)] += 1
        print((n, k, q, t), "profiles", sorted(results.items()))
    profile(extremizers(25)[0], extremizers(12)[0], 7, 2, certify=True)
    low_example = (0, 2, 5, 8, 10, 13, 15, 20, 23, 28)
    high_example = (0, 2, 5, 8, 10)
    low_opt, high_opt = extremizers(29), extremizers(12)
    assert low_example in low_opt and high_example in high_opt
    result = profile(low_example, high_example, 7, 2, certify=True, local_core=True)
    assert result == (12, 0, 2)
    counts = Counter(profile(a, b, 7, 2, local_core=True)[2]
                     for a, b in product(low_opt, high_opt))
    print((29, 12, 7, 2), "deficit on the local matching core", dict(counts))
