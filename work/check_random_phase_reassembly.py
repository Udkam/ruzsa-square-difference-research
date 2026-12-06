"""Finite checks for paper/drafts/random-phase-reassembly.md; standard library only."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb, factorial, isqrt


def prohibited(delta):
    return isqrt(abs(delta)) ** 2 == abs(delta)


def neighbors(length):
    return [
        sum(1 << y for y in range(length) if x != y and prohibited(x - y))
        for x in range(length)
    ]


def independent_masks(adj):
    masks = [0]
    for x, neighborhood in enumerate(adj):
        masks.extend((mask | (1 << x)) for mask in masks[:] if not mask & neighborhood)
    return masks


def encode(adj, member, threshold):
    live = (1 << len(adj)) - 1
    marked = 0
    while live.bit_count() > threshold:
        vertices = (x for x in range(len(adj)) if live & (1 << x))
        x = max(vertices, key=lambda i: (live & adj[i]).bit_count())
        live ^= 1 << x
        if member & (1 << x):
            marked |= 1 << x
            live &= ~adj[x]
    return marked, live | marked


def kernel(delta, length):
    return Fraction(
        sum(length - abs(j) for j in range(1 - length, length) if prohibited(delta + j)),
        length ** 2,
    )


def subsets_allowed(vertices, cap):
    for size in range(cap + 1):
        yield from combinations(vertices, size)


def legal(physical):
    return all(not prohibited(x - y) for x, y in combinations(set(physical), 2))


def exact_labels(blocks, caps):
    value = 0
    for parts in product(*(subsets_allowed(v, b) for v, b in zip(blocks, caps))):
        merged = sum(parts, ())
        if len(merged) > value and legal(merged):
            value = len(merged)
    return value


def covered_labels(blocks, caps, masks):
    return max(
        sum(min(b, sum(bool(mask & (1 << x)) for x in v)) for v, b in zip(blocks, caps))
        for mask in masks
    )


def capacity(vertices):
    vertices = tuple(sorted(set(vertices)))
    return next(
        size
        for size in range(len(vertices), -1, -1)
        if any(legal(subset) for subset in combinations(vertices, size))
    )


def check_displacements():
    total = 0
    for labels in product((None, 0, 2), repeat=6):
        old = [i for i, shift in enumerate(labels) if shift is not None]
        moved = [i + shift for i, shift in enumerate(labels) if shift is not None]
        left, right = capacity(old), capacity(moved)
        assert left <= 2 * right and right <= 2 * left
        total += 1
    return total


def check_block_permutations():
    count = 0
    k = 5
    for width, squarefree in [(1, 1), (2, 2), (3, 3), (4, 1), (6, 6)]:
        points = sorted(set((0, 2, 3, 5, 7, 9, 10, 14)) & set(range(k * width)))
        sample_slots = [i for i in range(k) if width * i in points]
        test_cover = {0, 2, 4}
        histogram = Counter()
        for pi in permutations(range(k)):
            moved = [width * pi[x // width] + x % width for x in points]
            fibers = [[x // width for x in moved if x % width == r] for r in range(width)]
            cut_bound = 0
            for fiber in fibers:
                split = sum(capacity(i // squarefree for i in fiber if i % squarefree == a)
                            for a in range(squarefree))
                assert split == capacity(width * i for i in fiber)
                cut_bound += split
            assert capacity(moved) <= cut_bound
            histogram[sum(pi[i] in test_cover for i in sample_slots)] += 1
            count += 1
        size = len(sample_slots)
        for x in range(size + 1):
            expected = Fraction(comb(3, x) * comb(2, size - x), comb(k, size))
            assert Fraction(histogram[x], factorial(k)) == expected
    return count


def main():
    n, length = 12, 4
    adj = neighbors(n)
    independent = independent_masks(adj)
    for mask in independent:
        for threshold in (1, 3, 5):
            fingerprint, cover = encode(adj, mask, threshold)
            assert not (mask & ~cover)
            assert encode(adj, fingerprint, threshold) == (fingerprint, cover)

    for width in range(1, 12):
        for delta in range(50):
            value = kernel(delta, width)
            brute = Fraction(
                sum(prohibited(delta + i - j) for i, j in product(range(width), repeat=2)),
                width ** 2,
            )
            assert brute == value
            band = delta == 0 or any(abs(delta - r * r) < width for r in range(1, 12))
            assert bool(value) == band
            if value:
                assert Fraction(1, width ** 2) <= value <= 1

    # Include menus and binding quotas, with labels allowed to collide across blocks.
    vertices = [(0, 2, 5), (3, 7, 10), (2, 9)]
    caps = (2, 2, 1)
    global_masks = independent_masks(neighbors(n + length - 1))
    optima = Counter()
    for shift in product(range(length), repeat=len(vertices)):
        moved = [tuple(x + u for x in v) for v, u in zip(vertices, shift)]
        exact = exact_labels(moved, caps)
        assert exact == covered_labels(moved, caps, global_masks)
        optima[exact] += 1

    peak = max(independent, key=int.bit_count)
    points = [x for x in range(n) if peak & (1 << x)]
    blocks = [points[i::3] for i in range(3)]
    denomin = len(points) ** 2
    predicted = Fraction(1, len(points)) + 2 * sum(
        kernel(x - y, length) / denomin
        for left, right in combinations(blocks, 2)
        for x in left
        for y in right
    )
    costs = []
    for phase in product(range(length), repeat=len(blocks)):
        moved = [x + u for block, u in zip(blocks, phase) for x in block]
        costs.append(Fraction(sum(prohibited(x - y) for x in moved for y in moved), denomin))
    assert sum(costs) / len(costs) == predicted
    print(f"n={n}, D(n)={len(points)}, independent masks={len(independent)}")
    print("Fingerprint containment and replay passed at three stopping thresholds.")
    print("550 kernels matched both direct phase enumeration and band support.")
    print(f"Exact adaptive labeled optimum histogram over 64 translations: {dict(sorted(optima.items()))}")
    print(f"Mean ordered energy on a partitioned original extremizer: {predicted}")
    print(f"Verified both capacity inequalities for {check_displacements()} displacement maps.")
    print(f"Verified fiber decomposition and sampling laws across {check_block_permutations()} permutations.")


if __name__ == "__main__":
    main()
