"""Count actual roots and check the phase-rectangle estimates on exact hosts."""

from collections import Counter
from itertools import combinations, product
from math import isqrt

from check_first_square_capacity_increment import clique_search


def square(x):
    return isqrt(x) ** 2 == x


def exact_host(n):
    _, cliques, exists = clique_search(n)
    mask = (1 << n) - 1
    low, high = 0, n + 1
    while high - low > 1:
        mid = (low + high) // 2
        if exists(mask, mid):
            low = mid
        else:
            high = mid
    optimum = next(cliques(mask, low))
    return [i for i in range(n) if optimum >> i & 1]


def check(n):
    a = exact_host(n)
    b = sorted(n - 1 - x for x in a)
    m = len(a)
    width = isqrt(36 * n - 1) + 1
    tau = max(sum(d % j == 0 for j in range(1, d + 1)) for d in range(1, n + 1))
    max_window = max(sum(start <= x < start + width for x in a) for start in a)
    edges = {h: {(x, y) for x, y in product(a, b) if square(h + y - x)}
             for h in range(2 * n, 4 * n + 1)}
    counts = {h: Counter(x for x, _ in pairs) for h, pairs in edges.items()}
    anchors = a[0], a[m // 2], a[-1]
    total_energy = 0
    minimum_columns = m
    for g in range(2 * n, 3 * n + 1):
        phases = list(range(g, g + width))
        covered = set().union(*(edges[h] for h in phases))
        assert len(covered) == m * m
        for h in phases:
            e = len(edges[h])
            assert e * e <= m * (e + tau * m * m)
        factorial_sum = sum(d * (d - 1) for h in phases for d in counts[h].values())
        assert factorial_sum <= m * (m - 1) * tau * max_window
        total_energy += sum(counts[h][x] ** 2 for h in phases for x in anchors)

        # Erase, at each anchor separately, its busiest phase in this window.
        deleted = {x: max(phases, key=lambda h: counts[h][x]) for x in anchors}
        used = set()
        kept = []
        for y in b:
            menus = [[h for h in phases if h not in used and h != deleted[x]
                      and (x, y) in edges[h]] for x in anchors]
            chosen = next((t for t in product(*menus) if len(set(t)) == len(t)), None)
            if chosen is not None:
                used.update(chosen)
                kept.append((y, chosen))
        assert len(used) == len(anchors) * len(kept)
        assert all(square(h + y - x) for y, shifts in kept for x, h in zip(anchors, shifts))
        minimum_columns = min(minimum_columns, len(kept))

    long_energy = sum(counts[h][x] ** 2 for h in edges for x in anchors)
    assert total_energy <= width * long_energy
    for x, y in combinations(a, 2):
        for h, pairs in edges.items():
            assert sum((x, z) in pairs and (y, z) in pairs for z in b) <= tau
    assert minimum_columns >= 2
    print(f"n={n}, D(n)={m}, {n+1} windows, width={width}, three fixed anchors {anchors}; "
          f"at least {minimum_columns} phase-distinct columns after row-specific deletions.")


if __name__ == "__main__":
    for n in (49, 64):
        check(n)
