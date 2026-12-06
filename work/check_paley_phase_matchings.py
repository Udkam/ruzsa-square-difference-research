"""Check phase-wise edge abundance and aggregate common-neighbour bounds."""

from collections import Counter, defaultdict
from itertools import combinations, product
from math import comb, isqrt

from check_stable_thin_wing_square_cuts import exact_intervals, maximum_matching


def paley_counts(lower, upper, p):
    b = Counter(point % p for point in lower)
    c = Counter(point % p for point in upper)
    assert len(lower) == len(upper)
    m = len(lower)
    squares = {r * r % p for r in range(1, p)}
    norms = sum(v * v for v in b.values()) * sum(v * v for v in c.values())
    good = []
    for s in range(p):
        q_s = sum(c[x] * b[y] for x in c for y in b if (x - y - s) % p in squares)
        zero = sum(c[x] * b[(x - s) % p] for x in c)
        character = 2 * q_s - m * m + zero
        assert character * character <= p * norms
        assert zero * zero <= norms
        good.append(q_s)
    return good


def phase_graphs(lower, upper, width):
    graphs = defaultdict(lambda: defaultdict(set))
    for a, b in product(upper, lower):
        gap = a - b
        for r in range(isqrt(gap - 2 * width) + 1, isqrt(gap - width) + 1):
            graphs[gap - r * r][a].add(b)
    return graphs


def check_one(lower, upper, n, p, width, fibre_cap, interval_cap):
    m = len(lower)
    assert len(upper) == m and m > 0
    gap = min(upper) - max(lower)
    assert gap >= 4 * width
    assert all(0 <= x < n for x in lower | upper)
    assert all(isqrt(abs(a - b)) ** 2 != abs(a - b)
               for a, b in combinations(lower | upper, 2))
    good = paley_counts(lower, upper, p)
    graphs = phase_graphs(lower, upper, width)
    collisions = Counter()
    edges = Counter()
    selected = Counter()
    for h, graph in graphs.items():
        s = h % (p * p)
        into = Counter(b for targets in graph.values() for b in targets)
        edges[s] += sum(map(len, graph.values()))
        collisions[s] += sum(comb(len(targets), 2) for targets in graph.values())
        collisions[s] += sum(comb(degree, 2) for degree in into.values())
        selected[s] += len(maximum_matching(graph))

    r_lo = 2 * isqrt(gap - 2 * width)
    r_hi = 2 * isqrt(n - 1)
    xi = sum(
        sum(abs(a - b) % r == 0 for r in range(r_lo, min(r_hi, abs(a - b)) + 1))
        for side in (lower, upper)
        for a, b in combinations(side, 2)
    )
    assert sum(collisions.values()) <= interval_cap * xi
    for s in range(p * p):
        e, k_s = edges[s], collisions[s]
        assert k_s <= fibre_cap * xi
        assert selected[s] * (e + 2 * k_s) >= e * e
        if width * width >= 256 * p**4 * n:
            assert (4 * e * p * p) ** 2 * n >= (good[s % p] * width) ** 2
    return p * p, sum(v > 0 for v in collisions.values())


def exact_examples(capacities, hosts):
    phases = nonempty = 0
    for n, p in product(range(20, 81), (3, 5, 7)):
        points = sorted(hosts[n])
        m = len(points) // 4
        if m == 0:
            continue
        lower, upper = set(points[:m]), set(points[-m:])
        for width in range(1, (min(upper) - max(lower)) // 4 + 1):
            u = (width + p * p - 1) // (p * p)
            tested, collisions = check_one(
                lower, upper, n, p, width, capacities[u], capacities[width]
            )
            phases += tested
            nonempty += collisions
    return phases, nonempty


def wide_examples(hosts):
    phases = 0
    for p, seed_width, factor in product((3, 5, 7), (12, 28), (120, 160)):
        lower = hosts[seed_width]
        t = factor * p * p
        base = t * t + t
        upper = {x + base for x in lower}
        n = max(upper) + 1
        width = (min(upper) - max(lower)) // 6
        assert width * width >= 256 * p**4 * n
        tested, _ = check_one(lower, upper, n, p, width, len(lower), len(lower))
        phases += tested
    return phases


if __name__ == "__main__":
    capacities, hosts = exact_intervals(80)
    phases, nonempty = exact_examples(capacities, hosts)
    print(f"{phases} true-extremizer phase-class budgets, {nonempty} with collisions")
    print(f"{wide_examples(hosts)} wide phase-class edge-count bounds on actual legal lifts")
