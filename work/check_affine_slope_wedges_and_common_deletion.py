"""Check proportional and nonproportional true affine wedges across 436 slopes."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import isqrt

from check_first_square_capacity_increment import clique_search
from check_joint_high_difference_moments_in_affine_rows import ADAPTIVE_HIGH, ADAPTIVE_LOW
from check_shared_blockers_in_square_leaf_coalitions import independent


def squarefree_kernel(value):
    root_factor = max(r for r in range(1, isqrt(value) + 1) if value % (r * r) == 0)
    return value // (root_factor * root_factor)


def check():
    width = 29
    _, _, extendable = clique_search(width)
    assert not extendable((1 << width) - 1, 11)
    assert len(ADAPTIVE_LOW) == len(ADAPTIVE_HIGH) == 10
    assert independent(ADAPTIVE_LOW) and independent(ADAPTIVE_HIGH)

    labels = tuple(product(ADAPTIVE_LOW, ADAPTIVE_HIGH))
    potential = [(u, v, labels[v][0] - labels[u][0], labels[v][1] - labels[u][1])
                 for u, v in combinations(range(len(labels)), 2)
                 if labels[u][0] != labels[v][0] and labels[u][1] != labels[v][1]]
    kernels = {h: squarefree_kernel(h) for h in range(1, width)}
    nonproportional = defaultdict(list)
    proportional = defaultdict(list)
    edge_frequency = Counter()
    accumulated_degrees = [0] * len(labels)
    edge_total = wedge_total = proportional_total = squared_degree_total = 0
    for slope in range(width, 16 * width + 1):
        neighbours = [[] for _ in labels]
        for u, v, low_gap, high_gap in potential:
            distance = abs(low_gap + slope * high_gap)
            root = isqrt(distance)
            if root * root == distance:
                edge_total += 1
                edge_frequency[u, v] += 1
                neighbours[u].append((v, root))
                neighbours[v].append((u, root))
        for u, row in enumerate(neighbours):
            a, b = labels[u]
            accumulated_degrees[u] += len(row)
            squared_degree_total += len(row) ** 2
            for (v, r), (w, s) in combinations(sorted(row), 2):
                a_v, b_v = labels[v]
                a_w, b_w = labels[w]
                h_v, h_w = b_v - b, b_w - b
                d_v, d_w = a_v - a, a_w - a
                c = (abs(h_w) * d_v * (1 if h_v > 0 else -1)
                     - abs(h_v) * d_w * (1 if h_w > 0 else -1))
                assert abs(h_w) * r * r - abs(h_v) * s * s == c
                wedge_total += 1
                if c == 0:
                    assert h_w * d_v == h_v * d_w
                    assert kernels[abs(h_v)] == kernels[abs(h_w)]
                    proportional_total += 1
                    proportional[u, v, w].append(slope)
                else:
                    nonproportional[u, v, w].append(slope)

    assert (edge_total, wedge_total, proportional_total) == (20_114, 22_800, 1_316)
    assert squared_degree_total == 2 * (edge_total + wedge_total)
    assert max(map(len, nonproportional.values())) == 3
    assert max(map(len, proportional.values())) == 19

    index = {label: i for i, label in enumerate(labels)}
    witnesses = ((nonproportional, ((0, 11), (23, 8), (23, 13)), [29, 73, 169]),
                 (proportional, ((13, 11), (5, 23), (15, 8)), None))
    for table, (centre, first, second), expected in witnesses:
        v, w = sorted((index[first], index[second]))
        slopes = table[index[centre], v, w]
        if expected is None:
            assert len(slopes) == 19
        else:
            assert slopes == expected

    slope_count = 15 * width + 1
    samples = 4
    expected_edge_count = Fraction(samples * edge_total, slope_count)
    expected_degree_moment = (Fraction(samples * squared_degree_total, slope_count)
                              + Fraction(samples * (samples - 1) * sum(d * d for d in accumulated_degrees),
                                         slope_count ** 2))
    expected_multiplicity_squares = (expected_edge_count
                                    + Fraction(samples * (samples - 1)
                                               * sum(f * f for f in edge_frequency.values()), slope_count ** 2))
    common_bound = expected_edge_count ** 2 / (expected_degree_moment - expected_multiplicity_squares)
    assert 20 < common_bound < 100
    print("Exact width 29 seeds: 20,114 edges and 22,800 wedges, 1,316 proportional.")
    print("Maximum slope repetitions: nonproportional 3, proportional 19.")
    print(f"Four random slopes: expected common deletion certified at least {float(common_bound):.3f}.")


if __name__ == "__main__":
    check()
