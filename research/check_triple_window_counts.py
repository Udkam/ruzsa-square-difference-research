"""Integer and rational checks for the two square-step triple constructions."""

from fractions import Fraction
from itertools import combinations, product
from math import comb, isqrt


PATTERN = (0, 2, 5)
PAIR_OF_TRIPLES = (0, 2, 5, 12, 20, 32)


def positive_square(n):
    return n > 0 and isqrt(n) ** 2 == n


def independent(points):
    return all(not positive_square(abs(x - y)) for x, y in combinations(points, 2))


def parity_example():
    occupied_support = set()
    last = -1
    for block in range(36):
        step = (1, 4)[block % 2]
        start = last + 1
        while any(positive_square(start + j * step - v) for j in PATTERN for v in occupied_support):
            start += 1
        occupied_support.update(start + j * step for j in PATTERN)
        last = start + 5 * step
    assert last == 2652 and len(occupied_support) == 108 and independent(occupied_support)

    bits = list(product(range(2), repeat=3))
    for n in range(3):
        for visible in combinations(range(3), n):
            for values in product(range(2), repeat=n):
                matches = [x for x in bits if tuple(x[i] for i in visible) == values]
                assert sum(sum(x) % 2 == 1 for x in matches) * 2 == len(matches)
    full_given_odd = Fraction(sum(x == (1, 1, 1) for x in bits), sum(sum(x) % 2 for x in bits))
    odd_mass = Fraction(1, 6)
    family_mean = 18 * odd_mass * full_given_odd
    # Distinct blocks never both have odd labels in their two-block marginal.
    cross_moment = 0
    total_second = 2 * family_mean + 2 * cross_moment
    total_variance = total_second - (2 * family_mean) ** 2
    assert family_mean == Fraction(3, 4) and total_variance == Fraction(-3, 4)
    print(f"disjoint blocks=36; square-free support=108; last site={last}")
    print(f"one-family mean={family_mean}; cross moment={cross_moment}; total variance={total_variance}")


def occurrence_example():
    shape = set(PAIR_OF_TRIPLES)
    assert shape == set(PATTERN) | {12 + 4 * j for j in PATTERN}
    assert independent(shape)
    positive_gaps = {x - y for x in shape for y in shape if x > y}
    for shift in positive_gaps:
        assert not independent(shape | {shift + x for x in shape})
    square_residues = {i * i % 25 for i in range(25)}
    signed_gaps_mod_25 = {(x - y) % 25 for x in shape for y in shape if x != y}
    assert not square_residues & signed_gaps_mod_25
    base = {0, 2, 5, 7}
    lifted = {25 * b + f for b in base for f in shape}
    occurrences = {x for x in lifted if all(x + f in lifted for f in shape)}
    assert independent(base) and independent(lifted) and len(lifted) == 6 * len(base)
    assert occurrences == {25 * b for b in base}
    print(f"overlap distances checked={len(positive_gaps)}; nonzero signed residues checked={len(signed_gaps_mod_25)}")
    print(f"base size={len(base)}; lifted size={len(lifted)}; joint occurrences={len(occurrences)}")


def mixed_window_count():
    shape = PAIR_OF_TRIPLES
    points = {a + 25 * b + 625 * c for a, b, c in product(shape, repeat=3)}
    assert len(points) == 216 and independent(points)
    length = max(points) + 1
    width = (length + 1) // 2
    step = 4
    total = 0
    block_sizes = []
    class_sizes = []
    for start in range(0, length, width):
        block = [x for x in points if start <= x < start + width]
        counts = [sum(x % step == r for x in block) for r in range(step)]
        block_sizes.append(len(block))
        class_sizes.extend(counts)
        total += comb(len(block) - 3, 3) * sum(comb(n, 3) for n in counts)
    blocks = len(block_sizes)
    assert len(points) >= 16 * step * blocks
    assert 589824 * step**2 * blocks**5 * total >= len(points) ** 6
    assert 36 * total <= len(points) * max(class_sizes) ** 2 * max(block_sizes) ** 3
    print(f"occupied set={len(points)}; interval={length}; block sizes={block_sizes}; six-point pairs={total}")


if __name__ == "__main__":
    parity_example()
    occurrence_example()
    mixed_window_count()
