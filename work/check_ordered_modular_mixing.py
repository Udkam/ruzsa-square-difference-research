"""Compare signed rectangles with direct positive-difference residue counts."""

from collections import Counter
from itertools import combinations
from math import isqrt


def legal_digits(depth):
    digits = tuple(5 * k + x for k in range(5) for x in (0, 2))
    points = (0,)
    for _ in range(depth):
        points = tuple(digit + 25 * point for point in points for digit in digits)
    return points


def unit_squares(moduli):
    residues = [{r * r % p for r in range(1, p)} for p in moduli]
    product = 1
    for p in moduli:
        product *= p
    return product, {
        x for x in range(product)
        if all(x % p in squares for p, squares in zip(moduli, residues, strict=True))
    }


def rectangles(a, b, width, modulus, squares):
    midpoint = width // 2
    if width <= 1 or not a or not b:
        return 0, 0
    left_a = [x for x in a if x < midpoint]
    left_b = [x for x in b if x < midpoint]
    right_a = [x - midpoint for x in a if x >= midpoint]
    right_b = [x - midpoint for x in b if x >= midpoint]
    forward_left = rectangles(left_a, left_b, midpoint, modulus, squares)
    forward_right = rectangles(right_a, right_b, midpoint, modulus, squares)
    ordered_count = forward_left[0] + forward_right[0]
    pairs = forward_left[1] + forward_right[1]
    for left, right in ((left_a, right_b), (left_b, right_a)):
        left_residues = Counter(x % modulus for x in left)
        right_residues = Counter((x + midpoint) % modulus for x in right)
        ordered_count += sum(
            count_x * count_y
            for x, count_x in left_residues.items()
            for y, count_y in right_residues.items()
            if (y - x) % modulus in squares
        )
        pairs += len(left) * len(right)
    return ordered_count, pairs


def check_fixture(n, a, b, moduli):
    modulus, squares = unit_squares(moduli)
    assert modulus * modulus <= n
    for family in (a, b):
        assert all(0 <= x < n for x in family)
        assert all(isqrt(abs(x - y)) ** 2 != abs(x - y) for x, y in combinations(family, 2))
    ordered = sum(abs(x - y) % modulus in squares for x in a for y in b)
    sign_ignored = sum((y - x) % modulus in squares for x in a for y in b)
    padded_width = 1 << (n - 1).bit_length()
    tiled, pairs = rectangles(a, b, padded_width, modulus, squares)
    assert tiled == ordered
    assert pairs == len(a) * len(b) - len(set(a) & set(b))
    return ordered, sign_ignored, pairs


if __name__ == "__main__":
    sample = legal_digits(2)
    reflected = tuple(615 - x for x in sample)
    cases = (
        (140, sample[:21], tuple(x + 1 for x in sample[:23]), (11,)),
        (625, sample, reflected, (5, 3)),
        (700, sample[::2], sample[1::3], (7, 3)),
        (1340, tuple(x + 150 for x in sample), tuple(x + 410 for x in reflected), (7, 5)),
    )
    results = [check_fixture(*case) for case in cases]
    assert any(ordered != ignored for ordered, ignored, _ in results)
    assert sum(result[0] for result in results) > 0
    print("Ordered count, fixed-sign count, distinct-position pairs:")
    print(results)
