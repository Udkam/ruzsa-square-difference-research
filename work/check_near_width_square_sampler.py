"""Exact finite checks for injections between near-equal square graphs."""

from collections import Counter
from itertools import combinations
from math import isqrt


def neighborhoods(width):
    squares = [root * root for root in range(1, isqrt(width - 1) + 1)]
    return tuple(
        sum(1 << y for distance in squares for y in (x - distance, x + distance) if 0 <= y < width)
        for x in range(width)
    )


def elements(mask):
    while mask:
        bit = mask & -mask
        mask ^= bit
        yield bit.bit_length() - 1


def check_injection(image, source, target, missing):
    if len(set(image.values())) != len(image):
        raise AssertionError("repeated image")
    for x, y in combinations(image, 2):
        assert not (source[x] >> y & 1) or target[image[x]] >> image[y] & 1
    extra_edges_twice = sum(row.bit_count() for row in target) - sum(row.bit_count() for row in source)
    deleted_edge_budget = sum(source[x].bit_count() for x in elements(missing))
    discrepancy = sum(abs(target[y].bit_count() - source[x].bit_count()) for x, y in image.items())
    assert discrepancy <= extra_edges_twice + 3 * deleted_edge_budget
    return any(len({y - slope * x for x, y in image.items()}) == 1 for slope in (-1, 1))


def enumerate_injections(n, h, omitted):
    source, target = neighborhoods(n), neighborhoods(n + h)
    missing = sum(1 << x for x in omitted)
    present = ((1 << n) - 1) ^ missing
    possible = {
        x: sum(1 << y for y, row in enumerate(target) if row.bit_count() >= (source[x] & present).bit_count())
        for x in elements(present)
    }
    assigned = {}
    embeddings = affine = 0

    def visit(domains):
        nonlocal embeddings, affine
        if not domains:
            affine += check_injection(assigned, source, target, missing)
            embeddings += 1
            return
        x = min(domains, key=lambda v: (domains[v].bit_count(), -(source[v] & present).bit_count()))
        for y in elements(domains[x]):
            assigned[x] = y
            reduced = {
                u: allowed & ~(1 << y) & (target[y] if source[x] >> u & 1 else -1)
                for u, allowed in domains.items() if u != x
            }
            if all(reduced.values()):
                visit(reduced)
        if domains[x]:
            del assigned[x]

    visit(possible)
    return embeddings, affine


def check_shifted_tail(n, k):
    source, target = neighborhoods(n), neighborhoods(n + 1)
    image = tuple(x + (x >= n - k) for x in range(n))
    errors = sum(
        not (target[image[x]] >> image[y] & 1)
        for x in range(n) for y in elements(source[x]) if x < y
    )
    by_stride = sum(
        max(0, min(n - k, n - d) - max(0, n - k - d))
        for d in (r * r for r in range(1, isqrt(n - 1) + 1))
    )
    assert errors == by_stride
    largest_agreement = max(
        max(Counter(y - slope * x for x, y in enumerate(image)).values())
        for slope in (-1, 1)
    )
    assert n - largest_agreement == k
    assert errors >= k * (isqrt(n - k) - isqrt(k - 1))
    assert errors <= k * isqrt(n - 1)
    assert not (target[image[n - k - 1]] >> image[n - k] & 1)


if __name__ == "__main__":
    instances = total = affine = 0
    for n in range(6, 17):
        for h in range(3):
            for omitted in ((), (0,), (n // 2,)):
                copies, rigid = enumerate_injections(n, h, omitted)
                assert copies >= 2 * (h + 1)
                total += copies
                affine += rigid
                instances += 1
    print(f"{instances} exact small source/target instances, {total} injective homomorphisms, {affine} translations/reflections")

    for n in range(16, 161):
        source, target = neighborhoods(n), neighborhoods(n + 1)
        missing = source[0]
        assert missing.bit_count() == isqrt(n - 1)
        image = {x: n if x == 0 else x for x in range(n) if not (missing >> x & 1)}
        assert not check_injection(image, source, target, missing)
    print("145 finite non-affine near-equal-width samplers after deleting precisely the square neighbors of zero")

    stability_cases = 0
    for n in range(33, 257, 7):
        for k in (1, isqrt(n), n // 4):
            check_shifted_tail(n, k)
            stability_cases += 1
    print(f"{stability_cases} exact shifted-tail instances with failed unit edge and quantitative error bound")
