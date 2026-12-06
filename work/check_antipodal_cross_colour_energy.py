"""Verify cross-colour moments on actual exact square-difference-free hosts."""

from collections import Counter, defaultdict
from functools import cache
from itertools import combinations, islice, product
from math import isqrt

from check_antipodal_short_square_matchings import divisor_count, square_root
from check_first_square_capacity_increment import clique_search
from check_record_middle_digit_roots import capacities_from_ends, points, square_edges
from check_stable_thin_wing_square_cuts import maximum_matching


@cache
def divisors(value):
    return divisor_count(value)


def shifted_leaf_energy(leaves, roots, horizon):
    return sum(divisors(abs(residual) // 2) for a, b in product(leaves, repeat=2)
               for first, second in product(roots, repeat=2)
               if 0 < abs(residual := b - a - second * second + first * first) <= 2 * horizon
               and residual % 2 == 0)


def check_signed_branches(host, raw_arcs, horizon, capacities):
    degrees = defaultdict(Counter)
    for shift, x, y, signed_root in raw_arcs:
        degrees[signed_root][x] += 1
    leaf_cap = sum(divisors((b - a) // 2) for a, b in combinations(host, 2)
                   if b - a <= horizon and (b - a) % 2 == 0)
    coarse = len(host) * (capacities[horizon + 1] - 1) * max(
        divisors(d) for d in range(1, horizon // 2 + 1))
    assert 2 * leaf_cap <= 2 * coarse
    positive_moments = 0
    for row in degrees.values():
        energy = sum(degree * (degree - 1) for degree in row.values())
        assert energy <= 2 * leaf_cap
        positive_moments += energy > 0
    return len(degrees), positive_moments


def check_block_pairs(chosen, host, width, horizon):
    checks = nonzero = 0
    for length in (6, 11, 18):
        by_pair = defaultdict(list)
        blocks = {i: tuple(x for x in host if x // length == i) for i in range((width + length - 1) // length)}
        for shift, source, target, root in chosen:
            left, right = sorted((source // length, target // length))
            if left == right or (right - left - 1) * length + 1 <= horizon or root == 0:
                continue
            by_pair[left, right].append((shift, source, target, abs(root)))
        for (left, right), arcs in by_pair.items():
            roots = tuple(sorted({root for _, _, _, root in arcs}))
            for actor, other in ((left, right), (right, left)):
                rows = defaultdict(list)
                for shift, source, target, root in arcs:
                    if source // length == actor:
                        center, leaf = source, target
                    else:
                        center, leaf = target, source
                    rows[center].append((leaf, root))
                energy = 0
                for incidences in rows.values():
                    energy += len(incidences) * (len(incidences) - 1)
                    for (a, first), (b, second) in combinations(incidences, 2):
                        residual = b - a - (second * second - first * first) * (1 if other > actor else -1)
                        assert 0 < abs(residual) <= 2 * horizon and residual % 2 == 0
                assert energy <= 4 * shifted_leaf_energy(blocks[other], roots, horizon)
                nonzero += energy > 0
                checks += 1
    return checks, nonzero


def check_narrow_root_band():
    checks = 0
    for start, radius, horizon in ((200, 3, 10), (500, 6, 15), (1000, 9, 23)):
        root_pairs = tuple(product(range(start, start + radius + 1), repeat=2))
        for difference in range(0, (start + radius) ** 2 - start ** 2 + 2 * horizon + 1):
            visible = [(a, b) for a, b in root_pairs if abs(difference - b * b + a * a) <= 2 * horizon]
            assert len({b - a for a, b in visible}) <= 1
            assert len(visible) <= radius + 1
            checks += 1
    return checks


def check_balanced_stars():
    witnesses = []
    for k in (32, 64, 128):
        available = {-1: {-2 * s * s for s in range(1, k + 1)}, 1: {2 * s * s for s in range(1, k + 1)}}
        kept = []
        sign = 1
        while available[-1] and available[1]:
            pool = available[-1] | available[1]
            vertex = min(available[sign], key=lambda value: (sum(bool(square_root(abs(value - y))) for y in pool), abs(value)))
            kept.append(vertex)
            for side in (-1, 1):
                available[side] = {y for y in available[side] if y != vertex and not square_root(abs(vertex - y))}
            sign = -sign
        horizon = 2 * k * k
        spatial_root = horizon + 1
        center = horizon + spatial_root ** 2
        leaves = tuple(horizon + value for value in sorted(kept))
        assert not square_edges(leaves + (center,))
        assert all(square_root(abs(center - leaf) - abs(leaf - horizon)) == spatial_root
                   if leaf < horizon else square_root(abs(center - leaf) + abs(leaf - horizon)) == spatial_root
                   for leaf in leaves)
        witnesses.append((k, sum(leaf < horizon for leaf in leaves), sum(leaf > horizon for leaf in leaves)))
    return witnesses


if __name__ == "__main__":
    adjacency, cliques, extendable = clique_search(97)
    capacities = capacities_from_ends(97, adjacency, extendable)
    counts = Counter()
    for width in (13, 23, 35, 48, 55, 73, 86):
        for mask in islice(cliques((1 << width) - 1, capacities[width]), 5):
            host = points(mask)
            for horizon in (8, 18, 32):
                if width + horizon >= len(capacities):
                    continue
                raw = []
                chosen = []
                for s in range(1, isqrt(horizon // 2) + 1):
                    phase = 2 * s * s
                    available = defaultdict(set)
                    signed_roots = {}
                    for x, y in product(host, repeat=2):
                        value = y + phase - x
                        root = square_root(abs(value))
                        if root is None:
                            continue
                        signed_root = root if value >= 0 else -root
                        raw.append((phase, x, y, signed_root))
                        available[x].add(y)
                        signed_roots[x, y] = signed_root
                    matching = maximum_matching(available)
                    assert len(matching) >= 2 * len(host) - capacities[width + phase]
                    chosen.extend((phase, x, y, signed_roots[x, y]) for x, y in matching)
                branches, positive_branch_moments = check_signed_branches(host, raw, horizon, capacities)
                blocks, positive_block_moments = check_block_pairs(chosen, host, width, horizon)
                counts.update(host_range=1, branches=branches, branch_moments=positive_branch_moments,
                              blocks=blocks, block_moments=positive_block_moments)
    assert counts["branch_moments"] and counts["block_moments"]
    print("Exact hosts and cross-colour checks", dict(counts))
    print("Narrow root band offsets", check_narrow_root_band())
    print("Balanced legal star sizes (available colours, left, right)", check_balanced_stars())
