from fractions import Fraction
from collections import Counter
from itertools import combinations, combinations_with_replacement
from math import isqrt


def host_graph(width, vertices):
    squares = {root**2 for root in range(1, isqrt(width - 1) + 1)}
    return {
        point: {other for other in vertices if abs(point - other) in squares}
        for point in vertices
    }


def independent_sets(graph):
    families = [frozenset()]
    for point, neighbours in graph.items():
        families.extend(
            [family | {point} for family in families if family.isdisjoint(neighbours)]
        )
    return families


def color_sites(sites, graph):
    colors = []
    for point in sorted(sites):
        for color in colors:
            if color.isdisjoint(graph[point]):
                color.add(point)
                break
        else:
            colors.append({point})
    return colors


def verify_host(graph, activities):
    sites = tuple(graph)
    pairs = tuple(combinations(sites, 2))
    families = [
        (family, frozenset(p for p in sites if p not in family and family.isdisjoint(graph[p])))
        for family in independent_sets(graph)
    ]
    colors = {p: color_sites(graph[p], graph) for p in sites}
    counts = [0, 0, 0]
    for z in activities:
        weights = {
            size: z.numerator**size * z.denominator ** (len(sites) - size)
            for size in range(len(sites) + 1)
        }
        partition = sum(weights[len(family)] for family, _ in families)
        occupied = dict.fromkeys(sites, 0)
        available = dict.fromkeys(sites, 0)
        pair_signed = dict.fromkeys(pairs, 0)
        pair_available = dict.fromkeys(pairs, 0)
        exchanges = {p: [Fraction(0) for _ in colors[p]] for p in sites}
        for family, free in families:
            weight = weights[len(family)]
            signed = {
                p: z.denominator if p in family else -z.numerator if p in free else 0
                for p in sites
            }
            for p in family:
                occupied[p] += weight
                for i, color in enumerate(colors[p]):
                    sole_guards = sum(graph[y] & family == {p} for y in color)
                    exchanges[p][i] += weight * (1 + z) ** sole_guards
            for p in free:
                available[p] += weight
            for p, q in pairs:
                pair_signed[p, q] += weight * signed[p] * signed[q]
                if p in free and q in free:
                    pair_available[p, q] += weight
        for p in sites:
            assert occupied[p] == z * available[p]
            counts[0] += 1
            for value in exchanges[p]:
                assert value <= z * partition
                counts[1] += 1
        for p, q in pairs:
            expected = (z.numerator**2 * pair_available[p, q]) if q in graph[p] else 0
            assert expected == pair_signed[p, q]
            counts[2] += 1
    return counts


def check_fourth_moment_cancellations(width):
    graph = host_graph(width, set(range(width)))
    discrepancies = []
    for family in independent_sets(graph):
        discrepancies.append(
            {
                p: 1 if p in family else -1 if family.isdisjoint(graph[p]) else 0
                for p in graph
            }
        )
    checked = 0
    for points in combinations_with_replacement(graph, 4):
        multiplicities = Counter(points)
        if not any(
            count == 1 and graph[point].isdisjoint(multiplicities)
            for point, count in multiplicities.items()
        ):
            continue
        i, j, k, l = points
        assert sum(values[i] * values[j] * values[k] * values[l] for values in discrepancies) == 0
        checked += 1
    return checked


def check_horizon_partitions():
    def partition(graph, z):
        return sum(z ** len(family) for family in independent_sets(graph))

    checked = 0
    for width in range(2, 13):
        sites = set(range(width))
        nonsquares = {point for point in sites if isqrt(point) ** 2 != point}
        for vertices in (sites, nonsquares):
            whole = host_graph(width, vertices)
            for split in range(width):
                prefix = {point for point in vertices if point < split}
                initial = host_graph(width, prefix)
                for z in (Fraction(1, 2), Fraction(1), Fraction(2)):
                    extension_partition = 0
                    weighted_free = 0
                    for family in independent_sets(initial):
                        free = {
                            point
                            for point in vertices - prefix
                            if whole[point].isdisjoint(family)
                        }
                        weight = z ** len(family)
                        extension_partition += weight * partition(host_graph(width, free), z)
                        weighted_free += weight * len(free)
                    assert extension_partition == partition(whole, z)
                    assert z * weighted_free <= extension_partition - partition(initial, z)
                    checked += 1
    return checked


def main():
    totals = [0, 0, 0]
    for width in range(1, 17):
        sites = set(range(width))
        near = host_graph(width, sites)
        core = {0, width - 1}
        if len(core) == 2 and width - 1 not in near[0]:
            pinned = sites - core - near[0] - near[width - 1]
        else:
            pinned = sites - {0} - near[0]
        for vertices in (sites, pinned, {p for p in sites if p % 5 != 1}):
            counts = verify_host(
                host_graph(width, vertices), (Fraction(1, 2), Fraction(1), Fraction(2))
            )
            totals = [old + added for old, added in zip(totals, counts)]
    print(f"{totals[0]} site toggles, {totals[1]} exchange bounds, {totals[2]} pair identities")
    fourth_moments = sum(check_fourth_moment_cancellations(width) for width in range(1, 13))
    print(f"{fourth_moments} fourth-moment cancellations")
    print(f"{check_horizon_partitions()} exact horizon partition comparisons")


if __name__ == "__main__":
    main()
