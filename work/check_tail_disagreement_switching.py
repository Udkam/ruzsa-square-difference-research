from collections import Counter

from check_available_square_site_variance import host_graph, independent_sets


def components(graph, first, second):
    remaining = set(first ^ second)
    while remaining:
        todo = [remaining.pop()]
        part = set(todo)
        while todo:
            new_sites = graph[todo.pop()] & remaining
            remaining.difference_update(new_sites)
            part.update(new_sites)
            todo.extend(new_sites)
        yield part


def wing_counts(parts, wing):
    return [len(part & wing) for part in parts if not part.isdisjoint(wing)]


def polynomial(sizes):
    counts = Counter({0: 1})
    for size in sizes:
        counts.update({k + size: multiplicity for k, multiplicity in counts.items()})
    return counts


def verify_switching(graph, wing):
    families = independent_sets(graph)
    left = Counter()
    right = Counter()
    for first in families:
        first_wing = first & wing
        for second in families:
            if first_wing & second:
                continue
            parts = [part & wing for part in components(graph, first, second)]
            degree = len(first) + len(second)
            if not first_wing:
                sizes = [len(part) for part in parts if part]
                for k, multiplicity in polynomial(sizes).items():
                    left[k, degree] += multiplicity
            if all(part <= first_wing or part <= second for part in parts):
                right[len(first_wing), degree] += 1
    assert left == right
    return len(left)


def verify_four_step_family():
    expected_edges = {frozenset(edge) for edge in ((0, 1), (1, 2), (2, 3), (3, 4))}
    for r in range(2, 1025, 2):
        points = [2 * r**2, r**2, 0, (r - 1) ** 2, 2 * r**2 + 2]
        graph = host_graph(max(points) + 1, set(points))
        edges = {
            frozenset((i, j))
            for i, x in enumerate(points)
            for j, y in enumerate(points)
            if y in graph[x]
        }
        assert edges == expected_edges
    path = {i: {j for j in range(5) if abs(i - j) == 1} for i in range(5)}
    wing = {0, 4}
    families = independent_sets(path)
    past = [family for family in families if family.isdisjoint(wing)]
    merged = [
        (first, second) for first in past for second in families
        if 2 in wing_counts(components(path, first, second), wing)
    ]
    assert len(families) == 13 and len(past) == 5
    assert merged == [(frozenset({1, 3}), frozenset({0, 2, 4}))]


def main():
    cases = 0
    coefficients = 0
    for width in range(2, 13):
        sites = set(range(width))
        graph = host_graph(width, sites)
        for split in range(1, width):
            for wing in ({x for x in sites if x >= split},
                         {x for x in sites if x >= split and x % 2 == split % 2}):
                coefficients += verify_switching(graph, wing)
                cases += 1
    verify_four_step_family()
    print(f"{cases} tail fixtures, {coefficients} exact polynomial coefficients, 512 four-step paths")


if __name__ == "__main__":
    main()
