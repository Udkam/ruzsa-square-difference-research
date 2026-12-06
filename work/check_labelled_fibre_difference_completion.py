from fractions import Fraction
from math import isqrt

from check_stable_thin_wing_square_cuts import exact_intervals


def is_square(n):
    return n >= 0 and isqrt(n) ** 2 == n


def quotients(points, modulus, residue):
    return {x // modulus for x in points if x % modulus == residue}


def check_exact_examples():
    capacities, hosts = exact_intervals(80)
    exact_contact_host = {3, 5, 8, 11, 16, 23, 26, 29, 31, 43, 50, 53, 55, 58, 61, 63}
    examples = (
        (80, 20, 3, 5, 3, 2, {1, 3, 6, 8}, {1, 7}),
        (73, 20, 2, 2, 1, 4, {0, 2, 5, 12, 15, 17}, {1, 8, 14, 16}),
        (64, 16, 2, 3, 1, 2, {0, 2, 5, 7, 10, 13, 15}, {1, 7, 13, 15}),
    )
    for width, size, root, left, right, half_width, first, second in examples:
        host = exact_contact_host if width == 64 else hosts[width]
        modulus = root**2
        assert len(host) == capacities[width] == size
        assert all(not is_square(y - x) for x in host for y in host if x < y)
        assert quotients(host, modulus, left) == first
        assert quotients(host, modulus, right) == second
        actual = {y - x for x in first for y in second if abs(y - x) <= half_width}
        permitted = {
            h for h in range(-half_width, half_width + 1)
            if not is_square(abs(modulus * h + right - left))
        }
        assert actual == permitted
        for shift in range(-2, 3):
            square_gaps = {
                abs(y + shift - x)
                for x in first for y in second
                if y + shift != x and is_square(abs(y + shift - x))
            }
            assert len(square_gaps) >= (3 if width == 64 else 1)
    assert capacities[9] == 4
    assert capacities[16] == 7
    collisions = sum(len(quotients(exact_contact_host, 4, r)) ** 2 for r in range(4))
    assert Fraction(collisions, len(exact_contact_host) * capacities[16]) == Fraction(39, 56)
    assert Fraction(capacities[16] ** 2, capacities[4] * capacities[64]) == Fraction(49, 32)
    assert all(
        capacities[16] ** 5 * 2 ** (3 * j) > capacities[2**j] ** 5 * 2 ** 12
        for j in (1, 2, 3, 5, 6)
    )
    return len(examples)


def check_factorization():
    checked = 0
    for root in range(2, 12):
        modulus = root**2
        for label_difference in range(1 - modulus, modulus):
            if label_difference == 0:
                continue
            for shift in range(-10, 11):
                product = modulus * shift - label_difference
                assert product != 0
                by_square = set()
                by_factor = set()
                for k in range(4, 17):
                    difference = modulus * (k**2 - shift) + label_difference
                    assert difference > 0
                    if is_square(difference):
                        w = isqrt(difference)
                        assert (root * k - w) * (root * k + w) == product
                        by_square.add((k, w))
                for small in range(1, isqrt(abs(product)) + 1):
                    if product % small:
                        continue
                    for factor in {small, abs(product) // small}:
                        a = product // factor
                        if (factor + a) % (2 * root) or (factor - a) % 2:
                            continue
                        k, w = (factor + a) // (2 * root), (factor - a) // 2
                        if 4 <= k <= 16 and w > 0:
                            by_factor.add((k, w))
                assert by_square == by_factor
                checked += 1
    return checked


if __name__ == '__main__':
    print(f'{check_exact_examples()} exact hosts with complete short labelled tables')
    print(f'{check_factorization()} integer shifted-root factorizations')
