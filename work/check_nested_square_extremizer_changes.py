"""Exact changes through nested ordinary integer intervals with square differences."""

from collections import defaultdict, deque
from functools import reduce
from math import isqrt
from operator import and_, or_

from check_first_square_capacity_increment import clique_search


def mask_of(points):
    return sum(1 << x for x in points)


def points(mask):
    return {x for x in range(mask.bit_length()) if mask >> x & 1}


def jump_optima(limit):
    adjacency, cliques, extendable = clique_search(limit)
    yield 1, (1,)
    size = 1
    for n in range(2, limit + 1):
        last = 1 << (n - 1)
        if not adjacency[0] & last:
            continue
        interior = ((1 << n) - 1) & adjacency[0] & adjacency[n - 1]
        if extendable(interior, size - 1):
            yield n, tuple(cliques(interior, size - 1, 1 | last))
            size += 1


def no_square_difference(vertices):
    return all(isqrt(y - x)**2 != y - x for x in vertices for y in vertices if x < y)


def verify_layer_cut(left, right, sizes):
    """An independent min-cut computation, pricing omissions before temporal changes."""
    residual = defaultdict(dict)
    source, sink = "source", "sink"
    stages = sorted(sizes)
    total_copies = sum(sum(x < n for x in left | right) for n in stages)
    omission_price = total_copies + 1
    hard = omission_price * (total_copies + 1)

    def arc(a, b, cap):
        residual[a][b] = residual[a].get(b, 0) + cap
        residual[b].setdefault(a, 0)

    for index, n in enumerate(stages):
        for x in left:
            if x < n:
                arc(source, (n, x), omission_price)
        for y in right:
            if y < n:
                arc((n, y), sink, omission_price)
                for x in left:
                    if x < n and isqrt(abs(x-y))**2 == abs(x-y):
                        arc((n, x), (n, y), hard)
        if index:
            previous = stages[index - 1]
            for x in left | right:
                if x < previous:
                    old, new = (previous, x), (n, x)
                    a, b = (old, new) if x in left else (new, old)
                    arc(a, b, 1)

    flow = 0
    while True:
        parent = {source: None}
        queue = deque([source])
        while queue and sink not in parent:
            node = queue.popleft()
            for neighbor, cap in residual[node].items():
                if cap and neighbor not in parent:
                    parent[neighbor] = node
                    queue.append(neighbor)
        if sink not in parent:
            break
        path = []
        node = sink
        while node != source:
            path.append((parent[node], node))
            node = parent[node]
        increment = min(residual[a][b] for a, b in path)
        for a, b in path:
            residual[a][b] -= increment
            residual[b][a] += increment
        flow += increment
    omissions = total_copies - sum(sizes.values())
    assert flow - omissions * omission_price == 9
    selected = []
    for n in stages:
        state = {x for x in left if x < n and (n, x) in parent}
        state |= {x for x in right if x < n and (n, x) not in parent}
        assert len(state) == sizes[n] and no_square_difference(state)
        selected.append(state)
    assert sum(len(a - b) for a, b in zip(selected, selected[1:])) == 9


def check():
    states = {0: 0}
    forced_on = 0
    unary = 0
    forced = {}
    reported = {}
    chosen = set()
    common = set()
    early_sizes = {}
    explicit_cost = 0
    late_edits = {
        38: ({2, 7, 12}, {3, 27, 32, 37}),
        43: ({17}, {8, 42}),
        48: ({22}, {13, 47}),
        53: ({3, 27}, {2, 39, 52}),
        58: ({8, 32}, {7, 44, 57}),
    }
    left = {0, 2, 5, 7, 10, 12, 15, 17, 20, 22, 34, 39, 44, 52, 57}
    right = {3, 8, 13, 27, 32, 37, 42, 47}
    assert no_square_difference(left) and no_square_difference(right)
    for n, maxima in jump_optima(86):
        must = reduce(and_, maxima)
        may = reduce(or_, maxima)
        forced[n] = points(must)
        unary += (forced_on & ~may).bit_count()
        forced_on = (forced_on & may) | must
        if n == 68:
            classes = defaultdict(list)
            for previous, spent in states.items():
                classes[spent].append(min((previous & ~b).bit_count() for b in maxima))
            assert [(v, len(classes[v]), min(classes[v])) for v in (9, 10, 11)] == [
                (9, 1, 3), (10, 7, 3), (11, 19, 1)
            ]
            assert len(states) == 1060 and len(maxima) == 99
        states = {
            b: min(spent + (a & ~b).bit_count() for a, spent in states.items())
            for b in maxima
        }
        best = min(states.values())
        reported[n] = (len(maxima), best, unary)
        if n <= 63:
            early_sizes[n] = maxima[0].bit_count()
            drop, add = late_edits.get(n, (set(), {n - 1}))
            assert drop <= chosen
            chosen = (chosen - drop) | add
            common.update(chosen)
            explicit_cost += len(drop)
            assert mask_of(chosen) in maxima
            assert explicit_cost == best == unary
        if n < 68:
            assert best == unary

    assert common == left | right and not left & right
    verify_layer_cut(left, right, early_sizes)
    assert all(reported[n][1:] == v for n, v in
               ((35,(0,0)), (38,(3,3)), (43,(4,4)), (48,(5,5)),
                (53,(7,7)), (58,(9,9)), (66,(9,9)), (68,(12,11)),
                (71,(13,12)), (73,(14,14)), (81,(15,15)), (86,(20,19))))
    for n, x, count in ((13, 12, 1), (38, 3, 6), (86, 28, 2)):
        assert x in forced[n] and reported[n][0] == count
    assert {12 - 3, 28 - 12, 28 - 3} == {9, 16, 25}
    return reported


if __name__ == "__main__":
    print("length | exact optima | minimum total deletions | forced-coordinate bound")
    for n, (count, optimum, unary) in check().items():
        print(f"{n:>6} | {count:>12} | {optimum:>23} | {unary:>23}")
