"""Check repeated signed gap pairs and the sharp three-coefficient family."""

from collections import defaultdict
from math import isqrt

from check_first_square_capacity_increment import clique_search
from check_joint_high_difference_moments_in_affine_rows import graph_data, minimum_vertex_cover


def is_square(value):
    return value >= 0 and isqrt(value) ** 2 == value


def check_short_windows(n):
    gap_pairs = {}
    occurrences = defaultdict(list)
    for slope in range(n, 16 * n + 1):
        gaps = {
            (h, r * r - slope * h)
            for h in range(2, n)
            for r in range(isqrt(slope * h - n) + 1, isqrt(slope * h + n - 1) + 1)
        }
        gap_pairs[slope] = gaps
        for gap in gaps:
            occurrences[gap].append(slope)

    tests = 0
    for slope, gaps in gap_pairs.items():
        for step in range(1, isqrt(n) + 1):
            if slope + step not in gap_pairs:
                continue
            shared = gaps & gap_pairs[slope + step]
            assert len(shared) <= 7 * step
            if step <= 2:
                assert not shared
            tests += 1

    triples = 0
    for slopes in occurrences.values():
        for i in range(len(slopes) - 2):
            span = slopes[i + 2] - slopes[i]
            assert span**3 > n
            triples += 1
    return tests, triples


def check_sharp_family(x):
    a, b, c = x, x + 4, x + 2
    h = a * b * c
    residue = ((-b + a) * pow(b * c, -1, a)) % a
    root = 2 * h + ((-a + b * c * residue) * pow(2, -1, h)) % h
    assert (2 * root + a) % (b * c) == (2 * root + b) % a == 0
    roots = (root, root + a, root + a + b)
    d = root * root % h
    if is_square(d):
        d -= h
    assert not is_square(abs(d)) and not is_square(h)
    assert all((r * r - d) % h == 0 for r in roots)
    slopes = [(r * r - d) // h for r in roots]
    n = h + 1
    assert n <= slopes[0] < slopes[1] < slopes[2] <= 16 * n
    i, j = slopes[1] - slopes[0], slopes[2] - slopes[1]
    assert h * (j * a - i * b) == a * b * (a + b)
    assert 4 * (a + b) <= i + j <= 7 * (a + b)


def check_common_cover_fixture():
    n = 11
    seed = (0, 3, 5, 8, 10)
    _, _, extendable = clique_search(n)
    assert extendable((1 << n) - 1, 5)
    assert not extendable((1 << n) - 1, 6)
    graphs = [graph_data(seed, seed, slope)[1] for slope in (39, 40, 41)]
    assert [minimum_vertex_cover(graph) for graph in graphs] == [5, 5, 5]
    union = [a | b | c for a, b, c in zip(*graphs, strict=True)]
    assert sum(mask.bit_count() for mask in union) == 2 * (5 + 5 + 7)
    assert minimum_vertex_cover(union) == 11


if __name__ == "__main__":
    totals = [check_short_windows(n) for n in range(4, 53)]
    examples = range(5, 1002, 4)
    for x in examples:
        check_sharp_family(x)
    check_common_cover_fixture()
    print(f"{sum(t for t, _ in totals):,} coefficient pairs, "
          f"{sum(t for _, t in totals):,} successive triples of repeated gap occurrences, "
          f"{len(examples)} sharp-family instances, and the width-11 common-cover fixture")
