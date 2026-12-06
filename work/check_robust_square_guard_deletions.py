"""Check actual square-root guards and the two deletion counts on finite layouts."""

from collections import Counter
from itertools import combinations
from math import isqrt
from random import Random


def is_square(value):
    return isqrt(value) ** 2 == value


def square_free(points):
    return all(not is_square(y - x) for x, y in combinations(sorted(points), 2))


def digit_template(width):
    digits = {0, 2, 5, 7, 10, 12, 15, 17, 20, 22}
    points = []
    for value in range(width):
        rest = value
        while rest and rest % 25 in digits:
            rest //= 25
        if rest == 0:
            points.append(value)
    return points


def verify_layout(n, p):
    k = (n + p * p - 1) // (p * p)
    template = digit_template(k)
    assert square_free(template)
    row_lengths = [(n - 1 - b * p) // (p * p) + 1 for b in range(p)]
    translations = range(1 - k, k)
    counts = Counter(x + t for t in translations for x in template if 0 <= x + t < k)
    assert all(counts[x] == len(template) for x in range(k))

    rng = Random(100 + p)
    seed = set()
    for b, length in enumerate(row_lengths):
        t = rng.choice(translations)
        seed.update(b * p + p * p * (x + t) for x in template if 0 <= x + t < length)
    assert square_free(seed) and all(0 <= x < n and x % p == 0 for x in seed)

    square_residues = {r * r % p for r in range(1, p)}
    guard_neighbors = {}
    for guard in seed:
        for root in range(1, isqrt(n - 1) + 1):
            for y in (guard - root * root, guard + root * root):
                if 0 <= y < n and y % p != 0:
                    guard_neighbors.setdefault(y, set()).add(guard)

    root_checks = 0
    for y in range(n // 5, n - n // 5):
        if y % p == 0:
            continue
        depth = min(y, n - 1 - y)
        sign = 1 if (-y) % p in square_residues else -1
        root_class = next(r for r in range(1, p) if (y + sign * r * r) % p == 0)
        candidates = [y + sign * r * r for r in range(root_class, isqrt(depth) // 2 + 1, p)]
        assert len({(z // p) % p for z in candidates}) == len(candidates)
        assert all(0 <= z < n and z % p == 0 for z in candidates)
        actual = guard_neighbors.get(y, set())
        assert all(sign * (z - y) > 0 for z in actual)
        assert (set(candidates) & seed) <= actual
        root_checks += len(candidates)

    degrees = ((y, len(adjacent)) for y, adjacent in guard_neighbors.items())
    minimum_degree = 3
    bulk = []
    for y, degree in sorted(degrees):
        if degree >= minimum_degree and all(not is_square(y - x) for x in bulk):
            bulk.append(y)
            if len(bulk) == 64:
                break
    assert len(bulk) == 64
    removed = set().union(*(guard_neighbors[y] for y in bulk))
    repaired = (seed - removed) | set(bulk)
    assert square_free(repaired) and seed - repaired == removed

    pair_counts = Counter(pair for y in bulk for pair in combinations(sorted(guard_neighbors[y]), 2))
    for (a, b), count in pair_counts.items():
        gap = b - a
        divisors = sum(1 if r * r == gap else 2 for r in range(1, isqrt(gap) + 1) if gap % r == 0)
        assert count <= 2 * divisors
    edge_count = sum(len(guard_neighbors[y]) for y in bulk)
    assert len(bulk) * minimum_degree <= edge_count <= 2 * isqrt(n - 1) * len(removed)
    assert len(bulk) * minimum_degree * (minimum_degree - 1) <= 2 * sum(pair_counts.values())
    return len(seed), len(removed), root_checks, len(pair_counts)


if __name__ == "__main__":
    for n, p in ((65_536, 23), (131_072, 31)):
        seed, removed, roots, pairs = verify_layout(n, p)
        print(f"N={n}: {seed} guards, {removed} deletions for a fixed legal 64-point menu, "
              f"{roots} selected-root checks, {pairs} common-guard pair checks.")
