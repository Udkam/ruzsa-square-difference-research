"""Exact checks for point-level repairs of ordered modular conflicts."""

from collections import defaultdict
from fractions import Fraction
from functools import cache
from itertools import combinations
from math import gcd, isqrt, lcm

from check_ordered_variable_period_renewal import squarefree_kernel
from check_stable_thin_wing_square_cuts import exact_intervals


@cache
def square_residues(modulus):
    return {root * root % modulus for root in range(modulus)}


def actual_conflicts(rows):
    predecessors = {x: set() for _, _, points in rows for x in points}
    for i, (m, c, points) in enumerate(rows):
        for j, (n, d, targets) in enumerate(rows):
            common = gcd(m, n)
            if i == j or (d - c) % common not in square_residues(common):
                continue
            for y in targets:
                predecessors[y].update(x for x in points if x < y)
    return predecessors


def point_repair(rows, weights):
    predecessors = actual_conflicts(rows)
    point_weight = {
        x: w for (_, _, points), w in zip(rows, weights) for x in points
    }
    removed, costs = set(), []
    for (_, _, points), w in zip(rows, weights):
        right_to_left = tuple(sorted(points, reverse=True))
        source_weights = [
            sum(point_weight[x] for x in predecessors[y]) for y in right_to_left
        ]
        count = len(points)
        costs_by_tail = [
            tail * w + cost for tail, cost in enumerate(source_weights + [0])
        ]
        tail = min(range(count + 1), key=costs_by_tail.__getitem__)
        cost = costs_by_tail[tail]
        incoming = w * sum(source_weights)
        assert cost * cost <= 2 * incoming
        if all(weight == 1 for weight in weights):
            assert cost * (cost + 1) <= 2 * incoming
        removed.update(right_to_left[:tail])
        if tail < count:
            removed.update(predecessors[right_to_left[tail]])
        costs.append(cost)
    assert sum(point_weight[x] for x in removed) <= sum(costs)
    assert all(y in removed or sources <= removed for y, sources in predecessors.items())

    for i, (m, c, points) in enumerate(rows):
        survivors = points - removed
        if not survivors:
            continue
        for j, (n, d, targets) in enumerate(rows):
            remaining = targets - removed
            common = gcd(m, n)
            if i != j and remaining and (d - c) % common in square_residues(common):
                assert max(remaining) < min(survivors)
    return removed, costs, sum(map(len, predecessors.values()))


def test_exact_hosts():
    capacities, hosts = exact_intervals(67)
    layouts = thresholds = moment_rows = 0
    modulus_tables = ((3,), (5,), (9,), (4, 6, 8, 9), (3, 5, 10, 15), (4, 7, 12))
    exponents = (Fraction(2, 5), Fraction(1, 2), Fraction(3, 5))
    for width in range(19, len(hosts)):
        is_record = [
            exponent
            for exponent in exponents
            if all(
                capacities[n] ** exponent.denominator * width ** exponent.numerator
                <= capacities[width] ** exponent.denominator * n ** exponent.numerator
                for n in range(1, width + 1)
            )
        ]
        for moduli in modulus_tables:
            groups = defaultdict(set)
            for i, x in enumerate(sorted(hosts[width])):
                modulus = moduli[i % len(moduli)]
                groups[modulus, x % modulus].add(x)
            rows = [(m, c, points) for (m, c), points in sorted(groups.items())]
            weighted = tuple(
                Fraction((i + 1) % 7 + 1, (i + 3) % 5 + 1)
                for i in range(len(rows))
            )
            for weights in ((1,) * len(rows), weighted):
                removed, _, _ = point_repair(rows, weights)
                layouts += 1
                thresholds += len(rows)
                for modulus, _, points in rows:
                    retained = points - removed
                    sf = squarefree_kernel(modulus)
                    if len(retained) <= sf:
                        continue
                    span = max(retained) - min(retained)
                    q = modulus * sf
                    for exponent in is_record:
                        power, root = exponent.numerator, exponent.denominator
                        assert (
                            (len(retained) - sf) ** root * (width * q) ** power
                            <= (capacities[width] * sf) ** root * span ** power
                        )
                        moment_rows += 1
    return layouts, thresholds, moment_rows


def test_sharp_guards():
    cases = 0
    for depth in range(1, 4):
        q = 25 ** depth
        guards = [0]
        for level in range(depth):
            guards += [g + 2 * 25 ** level for g in guards]
        for t, p in ((4, 17), (6, 23), (9, 29), (12, 37), (16, 59)):
            shift = pow(q * p, -1, 3)
            rows = []
            matching = []
            for guard in guards:
                left = [guard + q * p * (3 * i) for i in range(t)]
                right = [guard + q * p * (3 * i + shift) for i in range(t)]
                rows.extend(
                    (3 * q, row[0] % (3 * q), set(row)) for row in (left, right)
                )
                matching.extend(zip(left, right))
            points = sorted(x for _, _, row in rows for x in row)
            assert len(set(points)) == len(points)
            assert all(isqrt(y - x) ** 2 != y - x for x, y in combinations(points, 2))
            removed, costs, conflict_count = point_repair(rows, (1,) * len(rows))
            predecessors = actual_conflicts(rows)
            assert len({v for edge in matching for v in edge}) == 2 * len(matching)
            assert all(x in predecessors[y] for x, y in matching)
            assert conflict_count == len(guards) * t * (t + 1) // 2
            assert len(removed) == sum(costs) == len(matching) == len(guards) * t
            cases += 1
    return cases


def test_single_inversion():
    p, t = 61, 8
    ordered_colors = [1] * (t - 1) + [0, 1] + [0] * (t - 1)
    point_rows = [set(), set()]
    place = 0
    for color in ordered_colors:
        place += (color - place) % 3
        point_rows[color].add(place * p)
        place += 1
    points = sorted(point_rows[0] | point_rows[1])
    assert max(points) < p * p
    assert all(isqrt(y - x) ** 2 != y - x for x, y in combinations(points, 2))
    rows = [(3, color, points) for color, points in enumerate(point_rows)]
    removed, _, conflicts = point_repair(rows, (1, 1))
    assert len(removed) == conflicts == 1
    assert sorted(len(points - removed) for points in point_rows) == [7, 8]


def test_frozen_layouts():
    _, hosts = exact_intervals(61)
    phases_checked = collision_checks = 0
    for width in (25, 34, 43, 52, 61):
        table = (4, 6, 8, 9, 10, 12, 15)
        groups = defaultdict(set)
        for i, x in enumerate(sorted(hosts[width])):
            m = table[i % len(table)]
            groups[m, x % m].add(x)
        rows = [(m, c, points) for (m, c), points in sorted(groups.items())]
        weights = [Fraction(i % 3 + 1, (i % 5) + 1) for i in range(len(rows))]
        predecessor = actual_conflicts(rows)
        source_index = {x: i for i, (_, _, points) in enumerate(rows) for x in points}
        for p in (2, 3, 5):
            frozen = []
            for m, _, _ in rows:
                while m % p == 0:
                    m //= p
                frozen.append(m)
            period = lcm(*frozen)
            summed_costs = [0] * len(rows)
            summed_incoming = [0] * len(rows)
            for phase in range(period):
                active = [
                    i for i, (_, c, _) in enumerate(rows) if (phase - c) % frozen[i] == 0
                ]
                projected = [
                    (rows[i][0] // frozen[i], rows[i][1] % (rows[i][0] // frozen[i]), rows[i][2])
                    for i in active
                ]
                projected_conflicts = actual_conflicts(projected)
                active_points = set(projected_conflicts)
                assert all(
                    projected_conflicts[y] == predecessor[y] & active_points for y in active_points
                )
                _, costs, _ = point_repair(projected, [weights[i] for i in active])
                for j, cost in zip(active, costs):
                    summed_costs[j] += cost
                    summed_incoming[j] += weights[j] * sum(
                        weights[source_index[x]]
                        for y in rows[j][2] for x in projected_conflicts[y]
                    )
                phases_checked += 1
            for j, (_, d, row) in enumerate(rows):
                expected = 0
                for y in row:
                    for x in predecessor[y]:
                        i = source_index[x]
                        if (rows[i][1] - d) % gcd(frozen[i], frozen[j]) == 0:
                            expected += weights[i] * weights[j] * (period // lcm(frozen[i], frozen[j]))
                        collision_checks += 1
                assert summed_incoming[j] == expected
                assert summed_costs[j] ** 2 <= 2 * (period // frozen[j]) * summed_incoming[j]
    return phases_checked, collision_checks


if __name__ == "__main__":
    layouts, cuts, moments = test_exact_hosts()
    cases = test_sharp_guards()
    test_single_inversion()
    phases, collisions = test_frozen_layouts()
    print(f"{layouts} exact-host layouts, {cuts} target cut bounds, {moments} retained left-record moment rows")
    print(f"{cases} pure-(3,5) sharp conflict gadgets; one inversion repaired by one point")
    print(f"{phases} exact frozen CRT phases; {collisions} incoming-pair incidence checks")
