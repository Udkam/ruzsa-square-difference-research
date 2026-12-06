from collections import defaultdict
from fractions import Fraction
from itertools import combinations
from math import isqrt

from check_available_square_site_variance import host_graph, independent_sets
from check_tail_disagreement_switching import components, wing_counts


def powerset(points):
    items = tuple(points)
    for size in range(len(items) + 1):
        yield from (frozenset(part) for part in combinations(items, size))


def mark_law(families, prefix, activity, p):
    probability = defaultdict(Fraction)
    raw_derivative = defaultdict(Fraction)
    occupied = defaultdict(Fraction)
    norm = sum(activity ** len(sample) for sample in families)
    for sample in families:
        old = sample & prefix
        for marks in powerset(old):
            unmarked = old - marks
            weight = activity ** len(sample) * p ** len(marks) * (1 - p) ** len(unmarked) / norm
            probability[marks] += weight
            raw_derivative[marks] += weight * (len(marks) / p - len(unmarked) / (1 - p))
            for x in unmarked:
                occupied[marks, x] += weight
    return probability, raw_derivative, occupied


def residual_graph(graph, marks):
    remaining = set(graph) - marks
    for x in marks:
        remaining.difference_update(graph[x])
    return {x: graph[x] & remaining for x in remaining}


def partition(graph, prefix, old_activity, tail_activity):
    return sum(
        old_activity ** len(sample & prefix) * tail_activity ** len(sample - prefix)
        for sample in independent_sets(graph)
    )


def verify_marking(graph, prefix, activity, p):
    old_graph = {x: graph[x] & prefix for x in prefix}
    families = (independent_sets(old_graph), independent_sets(graph))
    old_law, full_law = [mark_law(group, prefix, activity, p) for group in families]
    assert old_law[0].keys() == full_law[0].keys()
    total_ratio = sum(activity ** len(a) for a in families[1]) / sum(
        activity ** len(b) for b in families[0]
    )
    flow = [defaultdict(Fraction), defaultdict(Fraction)]
    laws = (old_law, full_law)
    transitions = 0
    for marks, mass in old_law[0].items():
        residual = residual_graph(graph, marks)
        residual_old = {x: residual[x] & prefix for x in residual if x in prefix}
        old_activity = activity * (1 - p)
        actual_ratio = partition(residual, prefix, old_activity, activity) / partition(
            residual_old, prefix, old_activity, activity
        )
        assert actual_ratio * mass == total_ratio * full_law[0][marks]
        for x in residual_old:
            extended = marks | {x}
            for i, (probability, _, occupied) in enumerate(laws):
                marked_weight = occupied[marks, x] * p / (1 - p)
                assert probability[extended] == marked_weight
                flux = occupied[marks, x] / (1 - p)
                flow[i][marks] -= flux
                flow[i][extended] += flux
                transitions += 1
    for actual, (_, expected, _) in zip(flow, laws):
        assert all(actual[marks] == derivative for marks, derivative in expected.items())
    return len(old_law[0]), transitions


def check_path_bound(width, graph, prefix, marks):
    residual = residual_graph(graph, marks)
    residual_old = {x: residual[x] & prefix for x in residual if x in prefix}
    wing = set(residual) - prefix
    degree_bound = 2 * isqrt(width)
    s = Fraction(1, 4 * degree_bound)
    old_families = [(b, s ** len(b)) for b in independent_sets(residual_old)]
    full_families = [
        (a, s ** len(a & prefix)) for a in independent_sets(residual)
        if len(a & wing) >= 2
    ]
    total_pairs = Fraction(0)
    merged = Fraction(0)
    for first, w_first in old_families:
        for second, w_second in full_families:
            weight = w_first * w_second
            k = len(second & wing)
            total_pairs += weight * k * (k - 1) / 2
            if any(size >= 2 for size in wing_counts(components(residual, first, second), wing)):
                merged += weight
    divisor_bound = max(sum(n % d == 0 for d in range(1, n + 1)) for n in range(1, width + 1))
    path_factor = 16 * divisor_bound * s / (1 - (degree_bound * s) ** 2)
    assert merged <= path_factor * total_pairs
    return int(total_pairs > 0)


def check_low_guard_repair(graph):
    families = independent_sets(graph)
    repairs = 0
    for sample in families:
        for max_guards in range(3):
            small = {x for x in graph if len(graph[x] & sample) <= max_guards}
            for x in small:
                changed = (sample - graph[x]) | {x}
                assert all(graph[u].isdisjoint(changed) for u in changed)
                assert all(
                    len((graph[y] & changed) - {x}) <= max_guards
                    for y in graph[x] & small
                )
                repairs += 1
    return repairs


def main():
    marked_states = 0
    transitions = 0
    nonzero_path_checks = 0
    low_guard_repairs = 0
    for width in range(4, 12):
        sites = set(range(width))
        graph = host_graph(width, sites)
        low_guard_repairs += check_low_guard_repair(graph)
        for size in (2, 3, min(5, width - 1)):
            prefix = set(range(width - size))
            for activity in (Fraction(1, 2), Fraction(1), Fraction(2)):
                for p in (Fraction(1, 4), Fraction(1, 2), Fraction(3, 4)):
                    states, steps = verify_marking(graph, prefix, activity, p)
                    marked_states += states
                    transitions += steps
            for marks in (frozenset(), frozenset({0}), frozenset({max(prefix)})):
                nonzero_path_checks += check_path_bound(width, graph, prefix, marks)
    print(f"{marked_states} exact mark likelihoods, {transitions} exact transition weights")
    print(f"{nonzero_path_checks} nonzero paired-tail path comparisons")
    print(f"{low_guard_repairs} low-guard repairs")


if __name__ == "__main__":
    main()
