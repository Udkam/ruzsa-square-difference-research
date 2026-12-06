"""Verify local gain packing, the four-point witness and its exact cut table."""

from functools import lru_cache
from itertools import combinations
from math import isqrt


def square(n):
    return n > 0 and isqrt(n) ** 2 == n


@lru_cache(None)
def independent_masks(length):
    masks = [0]
    for y in range(length):
        conflicts = sum(1 << z for z in range(y) if square(y - z))
        masks += [mask | (1 << y) for mask in masks if not mask & conflicts]
    return masks


def bits(mask):
    while mask:
        lowest = mask & -mask
        yield lowest.bit_length() - 1
        mask -= lowest


def all_subset_values(degrees):
    counts = [0] * (1 << len(degrees))
    unions = [0] * len(counts)
    for mask in range(1, len(counts)):
        single = mask & -mask
        rest = mask ^ single
        unions[mask] = unions[rest] | degrees[single.bit_length() - 1]
        counts[mask] = max(mask.bit_count() - unions[mask].bit_count(),
                           max(counts[mask ^ (1 << i)] for i in bits(mask)))
    return counts


def check_local_inequality():
    checks = 0
    for old_length in range(3, 11):
        for window in (5, 8):
            old_neighbours = [sum(1 << j for j in range(old_length) if square(y - j))
                              for y in range(old_length, old_length + window)]
            for old in independent_masks(old_length):
                costs = all_subset_values([old & mask for mask in old_neighbours])
                optimum = max(costs[mask] for mask in independent_masks(window))
                for offsets, modulus in [([0], 1), ([0, 2], 5), ([0, 3], 5), ([0, 2, 5], 17 * 5)]:
                    if max(offsets) >= window:
                        continue
                    total = sum(costs[sum(1 << (t + y) for y in offsets)]
                                for t in range(window - max(offsets)))
                    n = (window + modulus ** 2 - 1) // modulus ** 2
                    for scale in (1, 2, 4, 6):
                        capacity = max(mask.bit_count() for mask in independent_masks(scale))
                        assert optimum * modulus * (n + scale - 1) >= capacity * total
                        checks += 1
    return checks


def forest_bound(degrees, mask):
    indices = list(bits(mask))
    classes = {i: i for i in indices}
    value = sum(1 - degrees[i].bit_count() for i in indices)
    edges = sorted(((degrees[i] & degrees[j]).bit_count(), i, j)
                   for i, j in combinations(indices, 2))
    for weight, i, j in reversed(edges):
        if classes[i] == classes[j]:
            continue
        first, second = classes[i], classes[j]
        classes = {k: first if label == second else label for k, label in classes.items()}
        value += weight
    return value


def rank_mod_two(rows):
    pivots = {}
    for row in rows:
        while row:
            i = row.bit_length() - 1
            if i not in pivots:
                pivots[i] = row
                break
            row ^= pivots[i]
    return len(pivots)


def check_physical_gadgets():
    # The elementary 25-digit code has ten mutually protected physical copies.
    modulus = 25
    copies = [5 * high + low for high in range(5) for low in (0, 2)]
    old = [modulus * a + c for c in copies for a in (0, 13, 28)]
    outer = [[modulus * y + c for y in (29, 77, 49, 64)] for c in copies]
    for pts in (old, sum(outer, [])):
        assert all(not square(abs(v - u)) for u, v in combinations(pts, 2))
    for index, group in enumerate(outer):
        degrees = [sum(1 << j for j, a in enumerate(old) if square(y - a)) for y in group]
        values = all_subset_values(degrees)
        assert values == [0] * 15 + [1]
        assert max(forest_bound(degrees, mask) for mask in range(16)) == 0
        assert all((degrees[i] >> (3 * index)) < 8 for i in range(4))
        assert all((degrees[i] % (1 << (3 * index))) == 0 for i in range(4))
    for m in range(1, 9):
        rows = [sum(1 << t for t in range(1 << m) if s & t == 0) for s in range(1 << m)]
        assert rank_mod_two(rows) == 1 << m
    return len(copies)


if __name__ == "__main__":
    print("packing inequalities:", check_local_inequality())
    print("physical isolated copies:", check_physical_gadgets())
    print("verified cut matrices up to 256 by 256 over F2")
