"""Compress low-degree old labels and compare with physical maximum independent sets."""
from collections import defaultdict
from functools import lru_cache
from itertools import combinations
from math import isqrt

from check_wide_exchange_paths import maximum_independent


def adjacent(x, y):
    d = abs(x - y)
    return d > 0 and isqrt(d) ** 2 == d


def good_tree_components(A, U):
    high = {}
    marked = set()
    edges = defaultdict(list)
    for a in A:
        neighbors = {u for u in U if adjacent(a, u)}
        if len(neighbors) >= 3:
            high[a] = neighbors
        elif len(neighbors) == 2:
            x, y = neighbors
            edges[x].append(y)
            edges[y].append(x)
        elif neighbors:
            marked.update(neighbors)
    good = []
    todo = set(U)
    while todo:
        first = min(todo)
        todo.remove(first)
        component, stack = {first}, [first]
        while stack:
            x = stack.pop()
            for y in edges[x]:
                if y in todo:
                    todo.remove(y)
                    component.add(y)
                    stack.append(y)
        count = sum(len(edges[x]) for x in component) // 2
        if (count == len(component) - 1 and not marked & component
                and not any(adjacent(x, y) for x, y in combinations(component, 2))):
            good.append(component)
    return good, high


def compressed(A, U):
    good, high = good_tree_components(A, U)
    best = 0
    winners = []
    for n in range(1, len(good) + 1):
        for selected in combinations(good, n):
            union = set().union(*selected)
            if any(adjacent(x, y) for x, y in combinations(union, 2)):
                continue
            fee = sum(bool(neighbors & union) for neighbors in high.values())
            if n - fee > best:
                best, winners = n - fee, list(selected)
    return best, winners, good, high


@lru_cache(None)
def capacity(points):
    return maximum_independent(points)


def verify():
    count = 0
    for L in range(3, 25):
        for A in maximum_independent(range(L), True):
            old = set(A)
            for W in (L + 1, L + 5, L + 10):
                for p in (3, 5, 7):
                    for c in range(p):
                        phase = set(range(c, W, p)) - old
                        for U in (phase, {x for x in phase if x >= L // 2}):
                            answer, _, _, _ = compressed(A, U)
                            assert len(A) + answer == capacity(tuple(sorted(old | U)))
                            count += 1
    A = (1, 4, 9, 12, 19, 22, 24, 27, 30, 32)
    assert capacity(tuple(range(33))) == len(A)
    raw = set(range(0, 51, 5))
    templates = list(maximum_independent(raw, True))
    def mixed(X):
        return capacity(tuple(sorted(set(A) | set(X))))
    best, winners, good, high = compressed(A, raw - set(A))
    assert len(templates) == 16 and max(map(mixed, templates)) == len(A)
    assert mixed([x for x in raw if x >= 33]) == len(A)
    assert mixed(raw) == len(A) + best == 11
    observed = {1, 4, 12, 15, 22, 25, 27, 30, 32, 35, 45}
    assert observed <= set(A) | raw and not any(adjacent(x, y) for x, y in combinations(observed, 2))
    tiny, tiny_winners, _, _ = compressed((1, 3), {0, 5})
    assert tiny == 1 and tiny_winners == [{0, 5}]
    print(count, "raw-menu comparisons; sixteen full-size templates fail in the 33-to-51 case")
    print("eligible trees", sorted(sorted(t) for t in good), "hubs", sorted(high),
          "winning trees", sorted(sorted(t) for t in winners))


def verify_external_degree_budget():
    count = 0
    for L in range(3, 19):
        divisors = {d: sum(d % j == 0 for j in range(1, d + 1)) for d in range(1, L + 1)}
        for A in maximum_independent(range(L), True):
            old = set(A)
            outer = range(L, L + 9)
            touched = {y: {x for x in old if adjacent(x, y)} for y in outer}
            for n in range(len(A) + 1):
                for removed in combinations(A, n):
                    deleted = set(removed)
                    possible = [len(N) for N in touched.values() if N <= deleted]
                    weighted = sum(d * (d - 1) for d in possible)
                    bound = 2 * sum(divisors[abs(x - y)] for x, y in combinations(removed, 2))
                    assert weighted <= bound
                    for d in (2, 3, 4):
                        assert sum(v >= d for v in possible) * d * (d - 1) <= bound
                    count += 1
    print(count, "actual deletion sets checked with the weighted exterior-degree bound")


if __name__ == "__main__":
    verify()
    verify_external_degree_budget()
