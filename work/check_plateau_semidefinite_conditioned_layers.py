"""Check the two-point moment construction over exact square-graph plateaus."""

from collections import defaultdict
from fractions import Fraction
from itertools import combinations
from math import isqrt

from check_stable_thin_wing_square_cuts import exact_intervals


def conflict(first, second):
    gap = abs(first - second)
    return gap > 0 and isqrt(gap) ** 2 == gap


def layer_coloring(layers, order):
    colors = {}
    for index in order:
        for point in layers[index]:
            colors.setdefault(point, index)
    for first, second in combinations(colors, 2):
        assert colors[first] != colors[second] or not conflict(first, second)
    return colors


def make_kernel(layers):
    size = len(layers)
    orders = [tuple((start + i) % size for i in range(size)) for start in range(size)]
    colors = [layer_coloring(layers, order) for order in orders + [orders[0]] * 18]
    vertices = set().union(*layers)
    kernel = {
        (first, second): Fraction(
            sum(color[first] == color[second] for color in colors), len(colors)
        )
        for first in vertices
        for second in vertices
    }
    return sorted(vertices), kernel


def dense_core(start, kernel):
    core = set(start)
    while True:
        row = {first: sum(kernel[first, second] for second in core) for first in core}
        density = sum(row.values()) / len(core)
        bad = {first for first in core if 2 * row[first] - 1 < density}
        if not bad:
            return sorted(core), density
        core.remove(min(bad))


def positive_semidefinite(matrix):
    work = [row.copy() for row in matrix]
    for i in range(len(work)):
        pivot = work[i][i]
        if pivot < 0:
            return False
        if pivot == 0:
            if any(work[i][j] != 0 for j in range(i + 1, len(work))):
                return False
            continue
        for j in range(i + 1, len(work)):
            for l in range(j, len(work)):
                work[j][l] -= work[i][j] * work[i][l] / pivot
    return True


def moments(vertices, core, rho, kernel, k):
    n = int((rho - 1) // (4 * k))
    assert n >= 2
    row = {
        first: sum(kernel[first, second] for second in core if first != second)
        for first in core
    }
    assert all(2 * value >= rho - 1 for value in row.values())
    total = sum(row.values())
    lam = Fraction(n * (n - 1), total)
    x = {first: n * row.get(first, 0) / total for first in vertices}
    matrix = {
        (first, second): (
            x[first] if first == second
            else lam * kernel[first, second] if first in row and second in row
            else Fraction(0)
        )
        for first in vertices
        for second in vertices
    }
    assert all(x[first] >= lam for first in core)
    assert sum(x.values()) == n
    assert all(Fraction(0) <= value <= Fraction(1, 4 * k) for value in x.values())
    for first in vertices:
        assert sum(matrix[first, second] for second in vertices) == n * x[first]
        for second in vertices:
            value = matrix[first, second]
            assert max(0, x[first] + x[second] - 1) <= value <= min(x[first], x[second])
            assert not conflict(first, second) or value == 0
    assert positive_semidefinite([
        [matrix[i, j] - x[i] * x[j] for j in core] for i in core
    ])
    return n, x, matrix


def check_convex_realization(colors, target, k, mandatory):
    options = defaultdict(list)
    for vertex, color in colors.items():
        if vertex != mandatory and target[vertex] > 0:
            options[color].append(vertex)
    anchor = {mandatory} if mandatory in colors else set()
    weights = defaultdict(Fraction)
    weights[frozenset(anchor)] = Fraction(k - len(options), k)
    for color_class in options.values():
        steps = sorted({0, 1} | {k * target[vertex] for vertex in color_class})
        for lower, upper in zip(steps, steps[1:]):
            subset = anchor | {vertex for vertex in color_class if k * target[vertex] >= upper}
            assert all(not conflict(a, b) for a, b in combinations(subset, 2))
            weights[frozenset(subset)] += (upper - lower) / k
    assert sum(weights.values()) == 1
    assert all(weight >= 0 for weight in weights.values())
    reconstructed = {vertex: sum(w for s, w in weights.items() if vertex in s) for vertex in colors}
    assert reconstructed == target


def check_layers(layers, vertices, x, matrix, k):
    count = 0
    for subfamily_size in range(1, min(k, len(layers)) + 1):
        for indices in combinations(range(len(layers)), subfamily_size):
            colors = layer_coloring([layers[i] for i in indices], range(len(indices)))
            check_convex_realization(colors, {v: x[v] for v in colors}, k, None)
            count += 1
            for i in vertices:
                if x[i] > 0:
                    condition = {v: matrix[i, v] / x[i] for v in colors}
                    check_convex_realization(colors, condition, k, i)
                    count += 1
                if x[i] < 1:
                    condition = {v: (x[v] - matrix[i, v]) / (1 - x[i]) for v in colors}
                    check_convex_realization(colors, condition, k, None)
                    count += 1
    return count


if __name__ == "__main__":
    capacities, hosts = exact_intervals(89)
    cases = ((23, 7, 1), (58, 6, 1), (74, 3, 1), (86, 4, 1))
    total_cases = total_conditions = 0
    for width, count, q in cases:
        old = hosts[width]
        end = width + q * q * (count - 1)
        assert len(old) == capacities[width] == capacities[end]
        layers = [set(a + q * q * h for a in old) for h in range(count)]
        vertices, kernel = make_kernel(layers)
        assert len(vertices) * capacities[count] >= count * len(old)
        full_rho = sum(kernel.values()) / len(vertices)
        core, rho = max(
            (dense_core(start, kernel) for start in (vertices, layers[0])),
            key=lambda item: item[1],
        )
        assert rho >= full_rho
        for k in (1, 2):
            if (rho - 1) // (4 * k) < 2:
                continue
            n, x, matrix = moments(vertices, core, rho, kernel, k)
            total_conditions += check_layers(layers, vertices, x, matrix, k)
            total_cases += 1
            print(f"I{width} to I{end}: {len(vertices)} sites, {len(core)} core sites, k={k}, n={n}")
    print(f"{total_cases} exact semidefinite systems, {total_conditions} exact conditional decompositions")
