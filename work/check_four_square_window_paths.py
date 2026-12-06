"""Recompute four-square path flow and actual two-color packing on integer windows."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations
from math import isqrt
from random import Random


def square(d):
    return d > 0 and isqrt(d) ** 2 == d


def compatible(x, points):
    return all(x != y and not square(abs(x - y)) for y in points)


def square_free(points):
    return all(not square(y - x) for x, y in combinations(sorted(points), 2))


def divisor_count(n):
    return sum(1 if r * r == n else 2 for r in range(1, isqrt(n) + 1) if n % r == 0)


def pair_sums(bound):
    pairs = defaultdict(list)
    for first in range(1, isqrt(bound) + 1):
        for second in range(1, isqrt(bound - first * first) + 1):
            pairs[first * first + second * second].append((first, second))
    return pairs


def check_jacobi(bound):
    signed_pairs = Counter(
        u * u + v * v
        for u in range(-isqrt(bound), isqrt(bound) + 1)
        for v in range(-isqrt(bound), isqrt(bound) + 1)
    )
    for d in range(1, bound + 1):
        direct = sum(signed_pairs[s] * signed_pairs[d - s] for s in range(d + 1))
        expected = 8 * sum(u for u in range(1, d + 1) if d % u == 0 and u % 4 != 0)
        assert direct == expected


def relative_paths(gap, pairs, banned_roots):
    paths = []
    for prefix in range(2, gap - 1):
        for a, b in pairs.get(prefix, ()):
            for c, d in pairs.get(gap - prefix, ()):
                roots = (a, b, c, d)
                if len(set(roots)) != 4 or not banned_roots.isdisjoint(roots):
                    continue
                relative = (0, a * a, prefix, gap - d * d, gap)
                if all(not square(y - x)
                       for i, x in enumerate(relative) for y in relative[i + 2:]):
                    paths.append(relative)
    return paths


def verify_path(path, banned_roots):
    roots = [isqrt(y - x) for x, y in zip(path, path[1:])]
    assert len(set(roots)) == 4 and banned_roots.isdisjoint(roots)
    assert all(x < y and root * root == y - x
               for x, y, root in zip(path, path[1:], roots))
    assert all(not square(y - x) for i, x in enumerate(path) for y in path[i + 2:])


def fixture():
    width = 4096
    digits = (0, 2, 5, 7, 10, 12, 15, 17, 20, 22)
    red_background = {625 * c + 25 * b + a for c in (0, 2, 5) for b in digits for a in digits
                      if 625 * c + 25 * b + a < width}
    blue_background = {x + 137 for x in red_background if x + 137 < width}
    assert square_free(red_background) and square_free(blue_background)
    left = sorted(red_background)[:27]
    right = sorted(red_background)[-27:]
    endpoints = [(x, y) for x in left for y in right if y - x >= width // 4 and (y - x) % 4]
    pairs = pair_sums(width)
    banned_roots = {1, 3}
    cached = {d: relative_paths(d, pairs, banned_roots) for d in {y - x for x, y in endpoints}}
    assert all(cached.values())

    for d, representations in cached.items():
        pairs_of_internal_positions = Counter(pair for path in representations
                                              for pair in combinations(path[1:4], 2))
        for (u, v), count in pairs_of_internal_positions.items():
            costs = [divisor_count(s) for s in (u, v - u, d - v)]
            assert count <= 4 * sum(costs)
        for path in representations:
            verify_path(path, banned_roots)

    fractional_load = [Fraction() for _ in range(width)]
    packed_vertices = set()
    packing = []
    red = set()
    blue = set()
    color_paths = []
    rng = Random(117)
    reservoir = {x for x in range(width) if rng.random() < 0.55}
    local_forbidden = {1477, 1478, 1479, 1480, 1481}
    reservoir_solutions = 0
    physical_paths = 0
    for x, y in endpoints:
        paths = [tuple(x + t for t in path) for path in cached[y - x]]
        paths = [path for path in paths if local_forbidden.isdisjoint(path[1:4])]
        assert paths
        physical_paths += len(paths)
        weight = Fraction(1, len(paths))
        local_load = Counter(v for path in paths for v in path)
        for v, count in local_load.items():
            fractional_load[v] += count * weight
        if any(set(path[1:4]) <= reservoir for path in paths):
            reservoir_solutions += 1
        found = next((path for path in paths if packed_vertices.isdisjoint(path)), None)
        if found:
            packing.append(found)
            packed_vertices.update(found)
        found = next((path for path in paths if (red | blue).isdisjoint(path)
                      and all(compatible(v, red) for v in path[::2])
                      and all(compatible(v, blue) for v in path[1::2])), None)
        if found:
            color_paths.append(found)
            red.update(found[::2])
            blue.update(found[1::2])

    assert physical_paths > 10_000 and reservoir_solutions > len(endpoints) // 2
    assert len(packing) >= 10 and 5 * len(packing) * max(fractional_load) >= len(endpoints)
    assert len(color_paths) >= 5 and square_free(red) and square_free(blue)
    red_repaired = red | {x for x in red_background - blue - red if compatible(x, red)}
    blue_repaired = blue | {x for x in blue_background - red - blue if compatible(x, blue)}
    assert square_free(red_repaired) and square_free(blue_repaired)
    assert red <= red_repaired - blue_repaired and blue <= blue_repaired - red_repaired
    return len(endpoints), physical_paths, len(packing), len(color_paths), reservoir_solutions


if __name__ == "__main__":
    check_jacobi(384)
    print("Jacobi checked for gaps 1 through 384.")
    n, candidates, packing, two_color, pool = fixture()
    print(f"{n} true endpoint pairs, {candidates} induced routes, {packing} disjoint routes, "
          f"{two_color} disjoint two-color routes, and {pool} connected pairs in the sampled pool.")
