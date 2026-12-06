"""Verify the common-neighbour and matching budgets in actual fibres."""

from collections import Counter, defaultdict
from itertools import combinations, product
from math import isqrt

from check_stable_thin_wing_square_cuts import exact_intervals, maximum_matching


def square(n):
    return n >= 0 and isqrt(n) ** 2 == n


def legal(points):
    return all(not square(abs(a - b)) for a, b in combinations(points, 2))


def branches(lower, upper, p, width):
    groups = defaultdict(lambda: defaultdict(lambda: defaultdict(set)))
    for a, b in product(upper, lower):
        gap = a - b
        for r in range(isqrt(gap - 2 * width) + 1, isqrt(gap - width) + 1):
            if r % p:
                h = gap - r * r
                groups[h][r % (p * p)][a].add(b)
    return {
        h: max(options.values(), key=lambda adj: sum(map(len, adj.values())))
        for h, options in groups.items()
    }


def check_budget(lower, upper, p, n, h_width, cap):
    assert len(lower) == len(upper)
    assert len({x % (p * p) for x in lower | upper}) == 1
    assert all(0 <= x < n for x in lower | upper) and legal(lower | upper)
    gap = min(upper) - max(lower)
    assert gap >= 4 * h_width
    graphs = branches(lower, upper, p, h_width)
    common = Counter()
    edges = loads = matchings = 0
    for adj in graphs.values():
        into = defaultdict(set)
        for a, targets in adj.items():
            into_targets = len(targets)
            edges += into_targets
            for b in targets:
                into[b].add(a)
            for pair in combinations(sorted(targets), 2):
                common[pair] += 1
        for sources in into.values():
            for pair in combinations(sorted(sources), 2):
                common[pair] += 1
        loads += sum(
            len(targets) + len(into[b]) - 1
            for a, targets in adj.items()
            for b in targets
        )
        matchings += len(maximum_matching(adj))

    r_lo = 2 * isqrt(gap - 2 * h_width)
    r_hi = 2 * isqrt(n - 1)

    def truncated(a, b):
        k = abs(a - b) // (p * p)
        return sum(k % e == 0 for e in range(r_lo, min(r_hi, k) + 1))

    xi = 0
    for side in (lower, upper):
        for a, b in combinations(sorted(side), 2):
            weight = truncated(a, b)
            xi += weight
            assert common[a, b] <= cap * weight
    assert loads <= edges + 2 * cap * xi
    assert matchings * loads >= edges * edges
    return edges, len(common), max(common.values(), default=0)


def exact_small(capacities, hosts):
    cases = positive = 0
    for n, p in product(range(20, 81), (3, 7, 11)):
        cells = defaultdict(list)
        for x in sorted(hosts[n]):
            cells[x % (p * p)].append(x)
        for row in cells.values():
            if len(row) < 2:
                continue
            m = len(row) // 2
            lower, upper = set(row[:m]), set(row[-m:])
            gap = min(upper) - max(lower)
            for h_width in range(1, gap // 4 + 1):
                u = (h_width + p * p - 1) // (p * p)
                edges, _, _ = check_budget(lower, upper, p, n, h_width, capacities[u])
                cases += 1
                positive += edges > 0
    return cases, positive


def separated_lifts(hosts):
    checked = 0
    for p, t, seed_width in product((3, 7), (73, 91), (12, 20, 28)):
        seed = hosts[seed_width]
        base = t * t + t
        lower = {p * p * x for x in seed}
        upper = {p * p * (x + base) for x in seed}
        n = max(upper) + 1
        h_width = (min(upper) - max(lower)) // 8
        assert h_width ** 2 >= 256 * n
        edges, _, _ = check_budget(lower, upper, p, n, h_width, len(seed))
        assert (16 * edges) ** 2 * n >= (len(seed) ** 2 * h_width) ** 2
        checked += 1
    return checked


if __name__ == "__main__":
    capacities, hosts = exact_intervals(80)
    cases, positive = exact_small(capacities, hosts)
    edges, common, max_reuse = check_budget({0, 18}, {171, 450}, 3, 451, 30, capacities[4])
    assert edges > 0 and common > 0 and max_reuse == capacities[4] == 2
    print(f"{cases} true exact fibre budgets, {positive} with nonempty edge sets")
    print(f"{separated_lifts(hosts)} deterministic wide SDF lifts with the square-root edge lower bound")
    print(f"one exact common-neighbour bound attained at D(4)={max_reuse}")
