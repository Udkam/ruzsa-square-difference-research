"""Exact maximum matchings and small menus of actual square shifts."""

from collections import Counter, deque
from functools import lru_cache
from itertools import combinations
from math import isqrt

from check_phase_distinct_square_rectangles import exact_host


def certified_matching(left, right, edges):
    """Return a matching and check a vertex cover of the same cardinality."""
    neighbors = {a: sorted(b for b in right if (a, b) in edges) for a in left}
    owner = {}

    def augment(a, visited):
        for b in neighbors[a]:
            if b in visited:
                continue
            visited.add(b)
            if b not in owner or augment(owner[b], visited):
                owner[b] = a
                return True
        return False

    for a in sorted(left):
        augment(a, set())
    matching = {(a, b) for b, a in owner.items()}
    assert len(matching) == len(set(owner.values()))
    seen_left = left - set(owner.values())
    seen_right = set()
    queue = deque(seen_left)
    while queue:
        a = queue.popleft()
        for b in neighbors[a]:
            if (a, b) in matching or b in seen_right:
                continue
            seen_right.add(b)
            if b in owner and owner[b] not in seen_left:
                seen_left.add(owner[b])
                queue.append(owner[b])
    cover_left = left - seen_left
    assert len(cover_left) + len(seen_right) == len(matching)
    assert all(a in cover_left or b in seen_right for a in left for b in neighbors[a])
    return matching


def check(n):
    a = set(exact_host(n))
    b = {n - 1 - x for x in a}
    m = len(a)
    h_width = isqrt(36 * n - 1) + 1
    edges = {h: {(x, y) for x in a for y in b if isqrt(h+y-x)**2 == h+y-x}
             for h in range(2*n, 3*n+h_width)}

    @lru_cache(maxsize=None)
    def menu_rank(menu):
        graph = set().union(*(edges[h] for h in menu))
        return len(certified_matching(a, b, graph))

    best_single = Counter()
    greedy_sizes = Counter()
    minimum_menu_sizes = Counter()
    for g in range(2*n, 3*n + 1):
        window = range(g, g + h_width)
        best_single[max(menu_rank((h,)) for h in window)] += 1
        remaining_a, remaining_b = a.copy(), b.copy()
        witness = []
        while remaining_a:
            ranked = [(h, certified_matching(remaining_a, remaining_b, edges[h]))
                      for h in window]
            shift, pairs = max(ranked, key=lambda item: (len(item[1]), -item[0]))
            assert pairs
            witness.append((shift, len(pairs)))
            remaining_a -= {x for x, _ in pairs}
            remaining_b -= {y for _, y in pairs}
        greedy_sizes[len(witness)] += 1
        # Enumerate menus by increasing size, with the greedy witness as an upper bound.
        minimum = next(menu for k in range(1, len(witness) + 1)
                       for menu in combinations(window, k) if menu_rank(menu) == m)
        minimum_menu_sizes[len(minimum)] += 1
        if g == 2*n:
            print(f"n={n}, first window: greedy {witness}, smallest menu {minimum}")
    print(f"n={n}, D(n)={m}, windows={n+1}; best individual ranks {dict(best_single)}; "
          f"greedy sizes {dict(greedy_sizes)}; smallest menu sizes {dict(minimum_menu_sizes)}.")


if __name__ == "__main__":
    for size in (49, 64):
        check(size)
