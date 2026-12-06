"""Check base-nine word differences and finite bounds on the matrix growth rate.

Run python -B research/nine_word_counts.py from the project root.  The direct
word-pair enumeration is independent of the carry calculation.  The final
bounds are finite averages of logarithms, displayed as decimal approximations.
"""
from collections import Counter
from math import fsum, log


DIGITS = (0, 2, 5, 8)
DIFFERENCES = Counter(x - y for x in DIGITS for y in DIGITS)
MATRICES = tuple(
    tuple(tuple(DIFFERENCES[u + carry - 9 * next_carry] for next_carry in range(2))
          for carry in range(2))
    for u in range(9)
)


def representations(value, width):
    """Count word pairs with the given nonnegative integer difference."""
    no_carry, carry = 1, 0
    for _ in range(width):
        value, digit = divmod(value, 9)
        (a, b), (c, d) = MATRICES[digit]
        no_carry, carry = no_carry * a + carry * c, no_carry * b + carry * d
    return no_carry if value == 0 else 0


def check_words(max_width):
    words = [0]
    print("width   distinct differences   positive square roots missing")
    for width in range(max_width + 1):
        counts = Counter(x - y for x in words for y in words)
        assert len(counts) == 2 * 9**width - 7**width
        assert all(counts[t] == representations(t, width) for t in range(9**width))
        missing = sum(counts[r*r] == 0 for r in range(1, 3**width))
        print(f"{width:5}   {len(counts):20}   {missing:29}")
        if width < max_width:
            words = [9 * x + digit for x in words for digit in DIGITS]


def rate_bounds(width):
    """Average log row sums over all digit blocks, grouping equal vectors."""
    vectors = Counter({(1, 1): 1})
    for _ in range(width):
        next_vectors = Counter()
        for ((a, b), (c, d)) in MATRICES:
            for (x, y), count in vectors.items():
                next_vectors[a*x + b*y, c*x + d*y] += count
        vectors = next_vectors
    assert sum(vectors.values()) == 9**width
    divisor = width * 9**width
    lower = fsum(count * log(y) for (x, y), count in vectors.items()) / divisor
    upper = fsum(count * log((x + y) / 2) for (x, y), count in vectors.items()) / divisor
    return lower, upper


if __name__ == "__main__":
    check_words(5)
    for width in (1, 2, 6):
        low, high = rate_bounds(width)
        print(f"block length {width}, lambda bounds (rounded): {low:.10f}, {high:.10f}")
