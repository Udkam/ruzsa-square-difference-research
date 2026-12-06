from collections import defaultdict
from fractions import Fraction
from math import isqrt

from check_available_square_site_variance import host_graph, independent_sets
from check_marked_prefix_information import mark_law, partition, powerset, residual_graph


def check_staged_ratios(graph, prefix, activity, p):
    old = {x: graph[x] & prefix for x in prefix}
    old_law, _, old_hits = mark_law(independent_sets(old), prefix, activity, p)
    full_law, _, full_hits = mark_law(independent_sets(graph), prefix, activity, p)
    s = activity * (1 - p)
    checked = 0
    direct_cuts = 0
    for marks in old_law:
        residual = residual_graph(graph, marks)
        old_residual = {x: residual[x] & prefix for x in residual if x in prefix}
        base = partition(old_residual, prefix, s, activity)
        full_base = partition(residual, prefix, s, activity)
        q = full_base / base
        for x in old_residual:
            direct_neighbors = residual[x] - prefix
            clipped = {
                y: neighbors - direct_neighbors
                for y, neighbors in residual.items()
                if y not in direct_neighbors
            }
            q_minus = partition(clipped, prefix, s, activity) / base
            pinned = residual_graph(graph, marks | {x})
            pinned_old = {y: pinned[y] & prefix for y in pinned if y in prefix}
            q_next = partition(pinned, prefix, s, activity) / partition(
                pinned_old, prefix, s, activity
            )
            a = old_hits[marks, x] / old_law[marks]
            b = full_hits[marks, x] / full_law[marks]
            conditional_clipped = sum(
                s ** len(sample & prefix) * activity ** len(sample - prefix)
                for sample in independent_sets(residual)
                if sample.isdisjoint(direct_neighbors)
            ) / full_base
            assert q_minus / q == conditional_clipped
            assert b / a == (q_next / q_minus) * conditional_clipped
            checked += 1
            direct_cuts += int(bool(direct_neighbors))
    return checked, direct_cuts


def tail_posterior(families, prefix, wing, p):
    mass = defaultdict(Fraction)
    hits = defaultdict(Fraction)
    for sample in families:
        occupied_prefix = sample & prefix
        for marks in powerset(occupied_prefix):
            weight = p ** len(marks) * (1 - p) ** (len(occupied_prefix) - len(marks))
            weight /= len(families)
            mass[marks] += weight
            for y in wing & sample:
                hits[marks, y] += weight
    return mass, hits


def check_mark_martingale(graph, prefix, left_time, right_time):
    wing = set(graph) - prefix
    families = independent_sets(graph)
    left, left_hits = tail_posterior(families, prefix, wing, left_time)
    right, right_hits = tail_posterior(families, prefix, wing, right_time)
    probability = left_time / right_time
    recovered_left = defaultdict(Fraction)
    joint_mean = defaultdict(Fraction)
    squared_jumps = defaultdict(Fraction)
    blocked_jumps = defaultdict(Fraction)
    for future_marks, mass in right.items():
        for earlier_marks in powerset(future_marks):
            new_marks = future_marks - earlier_marks
            weight = mass * probability ** len(earlier_marks) * (1 - probability) ** len(new_marks)
            recovered_left[earlier_marks] += weight
            for y in wing:
                before = left_hits[earlier_marks, y] / left[earlier_marks]
                after = right_hits[future_marks, y] / mass
                joint_mean[earlier_marks, y] += weight * after
                squared_jumps[y] += weight * (after - before) ** 2
                if graph[y].isdisjoint(earlier_marks) and not graph[y].isdisjoint(new_marks):
                    assert after == 0
                    blocked_jumps[y] += weight * before**2
    assert recovered_left == left
    assert all(value == joint_mean[key] for key, value in left_hits.items())
    for y in wing:
        initial_mean = Fraction(sum(y in sample for sample in families), len(families))
        assert blocked_jumps[y] <= squared_jumps[y] <= initial_mean * (1 - initial_mean)
    return len(wing), sum(value > 0 for value in blocked_jumps.values())


def main():
    cases = cut_cases = martingales = nonzero = 0
    for width in range(4, 12):
        sites = set(range(width))
        for allowed in (sites, {x for x in sites if isqrt(x) ** 2 != x}):
            graph = host_graph(width, allowed)
            prefix = {x for x in allowed if x < width - 3}
            for activity in (Fraction(1, 2), Fraction(1), Fraction(2)):
                total, cuts = check_staged_ratios(graph, prefix, activity, Fraction(1, 2))
                cases += total
                cut_cases += cuts
            total, blocked = check_mark_martingale(graph, prefix, Fraction(1, 4), Fraction(3, 4))
            martingales += total
            nonzero += blocked
    print(f"{cases} exact staged likelihood ratios, {cut_cases} nonempty direct cuts")
    print(f"{martingales} exact martingale variances, {nonzero} nonzero blocking budgets")


if __name__ == "__main__":
    main()
