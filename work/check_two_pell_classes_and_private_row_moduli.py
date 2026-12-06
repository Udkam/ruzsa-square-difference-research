"""Verify the two-class slope and the exact mixed row certificate."""

from fractions import Fraction
from itertools import combinations, product
from math import isqrt, lcm

from check_first_square_capacity_increment import clique_search
from check_shared_blockers_in_square_leaf_coalitions import independent


LOW = (0, 2, 5, 8, 10, 13, 15)
HIGH = (0, 2, 5, 7)
MODULI = (15, 7, 5, 21)
RETAINED = ((0, 15), (8, 15), (2, 8, 13), (10,))


def square_lags(centre, width):
    low, high = centre - (width - 1), centre + (width - 1)
    return tuple(r * r - centre for r in range(isqrt(low - 1) + 1, isqrt(high) + 1))


def check_pell_progression():
    x, y = 3, 1
    tested = 0
    for i in range(1, 9):
        x, y = 5 * x + 12 * y, 2 * x + 5 * y
        assert x * x - 6 * y * y == 3 and x % 3 == 0
        r_2, r_3 = x // 3, y
        slope = (r_2 * r_2 - 1) // 2
        assert r_2 * r_2 - 2 * slope == r_3 * r_3 - 3 * slope == 1
        if i == 1:
            assert (r_2, r_3, slope) == (9, 11, 40)
        width = min(500, slope // 2)
        for squareclass, root in ((2, r_2), (3, r_3)):
            for t in range(1, isqrt(width // squareclass) + 1):
                if 2 * root * t - 1 <= width - 1 + t * t:
                    continue
                lags = square_lags(squareclass * t * t * slope, width)
                assert lags == (() if t * t >= width else (t * t,))
                tested += 1
    print(f"Eight two-class slopes and {tested} protected gap windows verified.")


def check_exact_examples():
    _, _, extendable = clique_search(16)
    assert len(LOW) == 7 and independent(LOW) and max(LOW) < 16
    assert len(HIGH) == 4 and independent(HIGH) and max(HIGH) < 8
    assert not extendable((1 << 16) - 1, 8) and not extendable((1 << 8) - 1, 5)
    slope = 40
    assert {h: square_lags(slope * h, 16) for h in (2, 3, 5, 7)} == {
        2: (1,), 3: (1,), 5: (-4,), 7: (9,),
    }
    full_product = {x + slope * b for x, b in product(LOW, HIGH)}
    assert len(full_product) == 28 and independent(full_product)

    residues = []
    for b, modulus, row in zip(HIGH, MODULI, RETAINED):
        assert set(row) <= set(LOW)
        residues.append({(slope * b + x) % modulus for x in row})
    combined_modulus = lcm(*MODULI)
    cylinders = [{z for z in range(combined_modulus) if z % m in R}
                 for m, R in zip(MODULI, residues)]
    overlap = {(HIGH[i], HIGH[j]) for i, j in combinations(range(len(HIGH)), 2)
               if cylinders[i] & cylinders[j]}
    assert overlap == {(0, 2), (2, 5), (5, 7)}
    certifiers = {(0, 5): 5, (0, 7): 3, (2, 7): 7}
    for (b, c), prime in certifiers.items():
        i, j = HIGH.index(b), HIGH.index(c)
        assert MODULI[i] % prime == MODULI[j] % prime == 0
        squares = {r * r % prime for r in range(prime)}
        for x, y in product(RETAINED[i], RETAINED[j]):
            assert (slope * (c - b) + y - x) % prime not in squares
    mass = sum(Fraction(len(R), m) for m, R in zip(MODULI, residues))
    assert mass == Fraction(23, 35)
    masked_output = {x + slope * b for b, row in zip(HIGH, RETAINED) for x in row}
    assert len(masked_output) == 8 and independent(masked_output)
    print("Untouched exact D(16)=7 and D(8)=4: m=40 keeps all 28 labels.")
    print("Mixed certificate: eight labels, overlap exactly the safe path, mass 23/35.")


if __name__ == "__main__":
    check_pell_progression()
    check_exact_examples()
