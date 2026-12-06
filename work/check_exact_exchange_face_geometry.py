"""Decide degree caps 0 and 1 over the union of two exact square-free states."""

from itertools import combinations, product
from math import isqrt

from check_wide_exchange_paths import conflict, maximum_independent


def matching(left, right):
    mate = {}

    def augment(x, seen):
        for y in right:
            if y in seen or not conflict(x, y):
                continue
            seen.add(y)
            if y not in mate or augment(mate[y], seen):
                mate[y] = x
                return True
        return False

    for x in left:
        assert augment(x, set())
    return mate


def two_sat(variables, clauses):
    """Signed integer literals; Kosaraju's algorithm on implications."""
    graph = {literal: [] for i in range(1, variables+1) for literal in (i, -i)}
    reverse = {literal: [] for literal in graph}
    for a, b in clauses:
        for source, target in ((-a, b), (-b, a)):
            graph[source].append(target)
            reverse[target].append(source)
    order, seen = [], set()

    def finish(x):
        if x not in seen:
            seen.add(x)
            for y in graph[x]:
                finish(y)
            order.append(x)

    for x in graph:
        finish(x)
    component = {}
    for x in reversed(order):
        if x in component:
            continue
        group = len(component)
        stack = [x]
        while stack:
            y = stack.pop()
            if y not in component:
                component[y] = group
                stack.extend(reverse[y])
    if any(component[i] == component[-i] for i in range(1, variables+1)):
        return None
    return {i for i in range(1, variables+1) if component[i] > component[-i]}


def solve_two_states(first, second, outside, cap):
    if cap not in (0, 1):
        raise ValueError("the exact binary-clause reduction requires cap 0 or 1")
    first, second = set(first), set(second)
    common = first & second
    universe = sorted(first | second)
    var = {x: i for i, x in enumerate(universe, 1)}
    clauses = [(var[x], var[x]) for x in common]
    clauses += [(-var[x], -var[y]) for x, y in combinations(universe, 2) if conflict(x, y)]
    for y, x in matching(first-common, second-common).items():
        clauses.append((var[x], var[y]))
    for y in outside:
        neighbors = [var[x] for x in universe if conflict(x, y)]
        if cap == 0:
            clauses.extend((-i, -i) for i in neighbors)
        else:
            clauses.extend((-i, -j) for i, j in combinations(neighbors, 2))
    solution = two_sat(len(universe), clauses)
    if solution is None:
        return None
    return tuple(x for x in universe if var[x] in solution)


def degrees(old, outside):
    return tuple(sum(conflict(x, y) for x in old) for y in outside)


def count_by_frontier(first, second, outside, caps):
    """Count exact states under arbitrary degree caps along paired-variable order."""
    first, second = set(first), set(second)
    common = first & second
    pairs = sorted((x, y) for y, x in matching(first-common, second-common).items())
    edges = [(i, j) for i, (u, _) in enumerate(pairs) for j, (_, v) in enumerate(pairs)
             if i != j and conflict(u, v)]
    degree_limit = list(caps)
    cost = []
    for j, y in enumerate(outside):
        degree_limit[j] -= sum(conflict(x, y) for x in common)
        weights = []
        for u, v in pairs:
            no, yes = int(conflict(v, y)), int(conflict(u, y))
            fixed = min(no, yes)
            degree_limit[j] -= fixed
            weights.append((no-fixed, yes-fixed))
        cost.append(weights)
    if any(d < 0 for d in degree_limit):
        return 0

    # A row enters at its first varying bit and closes at its last.
    support = [[i for i, w in enumerate(weights) if any(w)] for weights in cost]
    spans = [(min(indices), max(indices)) if indices else (-1, -1) for indices in support]
    known_bits, split_rows = [], []
    states = {((), ()): 1}
    for t in range(len(pairs)):
        next_bits = sorted({min(i, j) for i, j in edges if min(i, j) <= t < max(i, j)})
        next_rows = [j for j, (lo, hi) in enumerate(spans) if lo <= t < hi]
        step_edges = [(i, j) for i, j in edges if max(i, j) == t]
        active_rows = [j for j, (lo, hi) in enumerate(spans) if lo <= t <= hi]
        next_states = {}
        for (old_bits, partial), count in states.items():
            bits = dict(zip(known_bits, old_bits))
            seen = dict(zip(split_rows, partial))
            for bit in (0, 1):
                bits[t] = bit
                if any(bits[i] > bits[j] for i, j in step_edges):
                    continue
                new_sum = {j: seen.get(j, 0) + cost[j][t][bit] for j in active_rows}
                if any(new_sum[j] > degree_limit[j] for j in active_rows):
                    continue
                key = (tuple(bits[i] for i in next_bits), tuple(new_sum[j] for j in next_rows))
                next_states[key] = next_states.get(key, 0) + count
        known_bits, split_rows, states = next_bits, next_rows, next_states
    return sum(states.values())


def run_checks():
    checks = 0
    for n in range(4, 19):
        width = isqrt(isqrt(n**3))
        old = list(maximum_independent(range(n), True))
        ext = range(n, n+width)
        examples = ([y] for y in ext)
        sets = [*examples, *(pair for pair in combinations(ext, 2) if not conflict(*pair))]
        for a, b in combinations(old, 2):
            universe = set(a) | set(b)
            candidates = [v for v in old if set(v) <= universe]
            for values in sets:
                for cap in (0, 1):
                    exact = any(max(degrees(v, values)) <= cap for v in candidates)
                    got = solve_two_states(a, b, values, cap)
                    assert (got is not None) == exact
                    if got is not None:
                        assert got in candidates and max(degrees(got, values)) <= cap
                    checks += 1
    print(f"{checks} exact degree-cap tests agree with exhaustive physical enumeration")
    a = (1, 4, 6, 9, 11, 14, 16)
    b = (0, 2, 5, 7, 10, 12, 15)
    assert set(maximum_independent(set(a) | set(b), True)) == {a, b}
    assert all(solve_two_states(a, b, (y,), 0) is not None for y in (22, 24))
    assert solve_two_states(a, b, (22, 24), 0) is None
    print("L=17: a seven-label edge and a minimal two-point zero-degree obstruction")
    a = (3, 6, 8, 11, 13, 16, 18, 21, 23, 26)
    b = (0, 2, 5, 7, 10, 15, 17, 20, 22, 28)
    states = [(0, 3, 5, 8, 13, 15, 18, 20, 23, 26),
              (6, 8, 11, 13, 16, 18, 21, 23, 26, 28), b]
    n, y = 29, 29
    all_optima = list(maximum_independent(range(n), True))
    assert a in all_optima and b in all_optima
    inside = set(a) | set(b)
    assert sum(set(v) <= inside for v in all_optima) == 11
    assert all(v in all_optima and set(v) <= inside and degrees(v, (y,)) == (2,)
               for v in states)
    majority = tuple(x for x in sorted(inside) if sum(x in v for v in states) >= 2)
    assert majority in all_optima and degrees(majority, (y,)) == (3,)
    print(f"L=29: three degree-two states have a degree-three majority {majority}")
    candidates = [v for v in all_optima if set(v) <= inside]
    count_checks = 0
    for outside in [(29,), (29, 31), (29, 31, 34)]:
        assert all(not conflict(x, y) for x, y in combinations(outside, 2))
        for caps in product(range(4), repeat=len(outside)):
            brute = sum(all(d <= cap for d, cap in zip(degrees(v, outside), caps))
                        for v in candidates)
            assert count_by_frontier(a, b, outside, caps) == brute
            count_checks += 1
    print(f"{count_checks} frontier counts with caps zero through three agree with enumeration")


if __name__ == "__main__":
    run_checks()
