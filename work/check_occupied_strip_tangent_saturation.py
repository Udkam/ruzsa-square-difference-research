"""Check complete real tangent tables, occupied-strip geometry, and protection."""

from itertools import combinations
from math import isqrt, prod

from check_first_square_capacity_increment import clique_search


COARSE = (2, 5, 7, 10, 12, 15, 22, 29, 36, 42, 49, 55, 57, 60, 63, 68,
          70, 75, 81, 87, 89, 92, 94)


def square(distance):
    return distance > 0 and isqrt(distance)**2 == distance


def verify_protection():
    primes = (5, 7, 11)
    modulus = prod(primes)
    positive = {value**2 % modulus for value in range(modulus)}
    signed = positive | {-value % modulus for value in positive}
    assert len(positive) == prod((prime + 1) // 2 for prime in primes)
    assert len(signed) <= 2 * len(positive)
    for old in COARSE:
        assert sum((old - shift) % modulus in signed for shift in range(modulus)) == len(signed)
    return len(signed), modulus


def check_tangent_tables():
    _, _, exists = clique_search(95)
    assert exists(sum(1 << point for point in COARSE), len(COARSE))
    assert not exists((1 << 95) - 1, len(COARSE) + 1)

    guard, radix, width = 5, 25, 120_000
    modulus = 36 * guard**2 * radix**3
    base = modulus // 2
    ambient = 4 * modulus**2
    local_span = isqrt(width) // 4
    small_digits = [residue + 5 * digit for residue in (0, 2) for digit in range(5)]
    fine_digits = [9 * guard**2 * digit for digit in small_digits]
    assert max(fine_digits) < width / 20
    shift = next(value for value in range(width // 2, width // 2 + 3 * guard**2 + 1)
                 if value % guard**2 == 0 and value % 3 == 2)
    signed = {sign * value**2 % guard for sign in (-1, 1) for value in range(guard)}
    cut = min(range(guard), key=lambda value: sum((old - value) % guard in signed for old in COARSE))
    survivors = [old for old in COARSE if (old - cut) % guard not in signed]

    left = {cut + modulus * label + fine: label for label in COARSE for fine in fine_digits}
    right = {cut + base**2 + modulus * label + shift + fine: label
             for label in COARSE for fine in fine_digits}
    assert max(left) < min(right) and max(right) < ambient
    assert len(left) == len(right) == len(COARSE) * len(fine_digits)
    actual = sorted(set(survivors) | left.keys() | right.keys())
    assert len(actual) == len(survivors) + len(left) + len(right)
    assert all(not square(y - x) for x, y in combinations(actual, 2))

    column_neighbors = {y: set() for y in right}
    for x, a in left.items():
        assert (x - cut) // modulus == a
        for y, b in right.items():
            assert (y - base**2 - cut) // modulus == b
            if a // local_span != b // local_span:
                continue
            root = base + b - a
            residual = y - x - root**2
            assert 3 * residual >= width and 4 * residual <= 3 * width
            assert (root + 1)**2 - (y - x) > width
            assert (y - x) - (root - 1)**2 > width
            column_neighbors[y].add(x)

    edge_count = sum(len(neighbors) for neighbors in column_neighbors.values())
    assert edge_count == 37_700
    checked = 0
    for y, other in combinations(right, 2):
        gap = right[other] - right[y]
        if gap == 0:
            continue
        common = column_neighbors[y] & column_neighbors[other]
        cy = y - base**2 - 2 * base * right[y] - right[y]**2
        co = other - base**2 - 2 * base * right[other] - right[other]**2
        assert all(abs(co - cy + 2 * left[x] * gap) <= 2 * width for x in common)
        labels = {left[x] for x in common}
        if labels:
            assert (max(labels) - min(labels)) * abs(gap) <= 2 * width
            checked += 1
    return len(actual), edge_count, checked


if __name__ == "__main__":
    signed, modulus = verify_protection()
    labels, edges, strips = check_tangent_tables()
    print(f"Complete tangent fixture: {labels} legal labels, {edges} actual near-square edges.")
    print(f"Verified {strips} occupied common-origin strips and the {signed}/{modulus} protector fraction.")
