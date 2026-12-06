"""Check exact conditioning, variable-depth schedules and directed CRT cycles."""

from fractions import Fraction
from itertools import combinations, product
from random import Random


def local_square(difference, prime, depth):
    residue = difference % prime**depth
    if residue == 0:
        return True
    valuation = 0
    while residue % prime == 0:
        residue //= prime
        valuation += 1
    return valuation % 2 == 0 and pow(residue, (prime - 1) // 2, prime) == 1


def square_step(left, right):
    return all(local_square(right[p][1] - left[p][1], p, min(left[p][0], right[p][0]))
               for p in left.keys() & right.keys())


def assert_schedule(rows):
    for i, (left, x, y) in enumerate(rows):
        assert 0 <= x < y <= 1
        for j, (right, a, b) in enumerate(rows):
            if i != j and square_step(left, right):
                assert b <= x


def pure_tree(rng):
    leaves = []

    def split(depth, residue, lower, upper):
        if depth and (depth == 6 or rng.randrange(4) == 0):
            leaves.append(({3: (depth, residue)}, lower, upper))
            return
        if depth % 2 == 0:
            middle = (lower + upper) / 2
            split(depth + 1, residue + 3**depth, lower, middle)
            split(depth + 1, residue, middle, upper)
        else:
            for digit in range(3):
                split(depth + 1, residue + digit * 3**depth, lower, upper)

    split(0, 0, Fraction(0), Fraction(1))
    return leaves


def projection(prime, depth, digits):
    return {sum(digit * prime**(2 * j) for j, digit in enumerate(word))
            for word in product(digits, repeat=(depth + 1) // 2)}


def check_conditioning():
    rng = Random(116029)
    for _ in range(20):
        leaves = pure_tree(rng)
        assert_schedule(leaves)
        score = Fraction(0)
        for cell, lower, upper in leaves:
            depth, _ = cell[3]
            active = (depth + 1) // 2
            assert upper - lower == Fraction(1, 2**active)
            score += Fraction(1, 3**(depth // 2) * 2**active)
        assert score == 1

    digits = {5: (0, 1), 13: (0, 1, 4)}
    projected = {(q, depth): projection(q, depth, word) for q, word in digits.items()
                 for depth in range(3)}
    for _ in range(32):
        rows, exact_weights, clique_probabilities = [], [], []
        start = Fraction(0)
        for _ in range(32):
            counts = ((3, rng.randrange(1, 7)), (5, rng.randrange(3)), (13, rng.randrange(2)))
            cell = {p: (e, rng.randrange(p**e)) for p, e in counts}
            if any(square_step(left, cell) for left, _, _ in rows):
                continue
            depth, _ = cell[3]
            active = (depth + 1) // 2
            width_power = 5 + (active - 5) % 4
            width = Fraction(1, 2**width_power)
            rows.append((cell, start, start + width))
            start += width
            exponent = (3 * width_power + active) // 4
            exact_weights.append(Fraction(1, 3**(depth // 2) * 2**exponent))
            probability = Fraction(1)
            for q, word in digits.items():
                e, _ = cell[q]
                probability *= Fraction(len(projected[q, e]), q**e)
            clique_probabilities.append(probability)

        assert_schedule(rows)
        total = Fraction(0)
        for a, b in product(range(25), range(13)):
            expected_slice = Fraction(0)
            for (cell, _, _), weight in zip(rows, exact_weights, strict=True):
                e, x = cell[5]
                f, y = cell[13]
                if (x - a) % 5**e in projected[5, e] and (y - b) % 13**f in projected[13, f]:
                    expected_slice += weight
            assert expected_slice <= 1
            total += expected_slice / 325
        assert total == sum(w * p for w, p in zip(exact_weights, clique_probabilities, strict=True))

    assert Fraction(2, 9)**3 * Fraction(25, 16)**10 < 1
    print("20 pure variable-depth saturating trees and 32 private-depth conditioned interval budgets")


def assert_directed_cycle(rows):
    n = len(rows)
    edges = {(i, j) for i, a in enumerate(rows) for j, b in enumerate(rows)
             if i != j and square_step(a, b)}
    assert edges == {(i, (i + 1) % n) for i in range(n)}


def check_cycles():
    assert_directed_cycle([{3: (2, x % 9), 5: (2, x % 25)} for x in (0, 1, 2, 3, 157, 131)])
    assert_directed_cycle([
        {3: (3, x % 27), 5: (2, x % 25)} for x in (0, 1, 2, 3, 7, 8, 639)
    ])

    for count in (2, 3, 5, 11, 32):
        bits = (count - 1).bit_length()

        def label(prime, index):
            if index is None:
                return sum(prime**(2 * j) for j in range(bits))
            return sum(2 * ((index >> j) & 1) * prime**(2 * j) for j in range(bits))

        rows = []
        for i in range(count):
            for color, indices in enumerate(((i, None, (i - 1) % count), (i, i, None), (None, i, i))):
                row = {3: (5, color * 3**4)}
                row.update({q: (2 * bits, label(q, index))
                            for q, index in zip((5, 13, 29), indices, strict=True)})
                rows.append(row)
        assert_directed_cycle(rows)
    print("Induced directed 6- and 7-cycles at moduli 225 and 675, and 3k-cycles on four fixed primes")


def check_shallow_optimum():
    grid = [{3: (1, x), 5: (1, y)} for y in range(5) for x in range(3)]

    def orderable(indices):
        remaining = set(indices)
        while remaining:
            sources = {i for i in remaining if all(i == j or not square_step(grid[j], grid[i])
                                                   for j in remaining)}
            if not sources:
                return False
            remaining -= sources
        return True

    path_support = [3 * y + x for y, x in enumerate((0, 1, 0, 1, 2))]
    assert orderable(path_support)
    assert not any(orderable(indices) for indices in combinations(range(15), 6))
    print("Mod 3 × 5: support size five is attainable and six is impossible")


if __name__ == "__main__":
    check_conditioning()
    check_cycles()
    check_shallow_optimum()
