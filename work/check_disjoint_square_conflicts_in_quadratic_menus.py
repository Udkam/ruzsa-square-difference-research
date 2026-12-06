"""Check the disjoint witnesses and structured exact-deletion fixtures."""

from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import gcd, isqrt

from check_first_square_capacity_increment import clique_search
from check_quadratic_cartesian_recoding_menus import square, value


def crt(a, m, b, p):
    return a + m * ((b - a) * pow(m, -1, p) % p)


def find_roots(scale, shift, step, left, right, residue, modulus):
    low, high = sorted((Fraction(step * left + shift, scale), Fraction(step * right + shift, scale)))
    first = isqrt(max(0, (low.numerator - 1) // low.denominator)) + 1
    last = isqrt(high.numerator // high.denominator)
    first += (residue - first) % modulus
    return range(first, last + 1, modulus)


def signed_subinterval(slope, offset, width):
    left, right = width // 4, 3 * width // 4
    margin = (right - left) // 8
    if abs(slope * left + offset) >= abs(slope * right + offset):
        right = left + margin
    else:
        left = right - margin
    return left, right, 1 if slope * left + offset > 0 else -1


def thin(values):
    keep = []
    for point in values:
        if all(not square(point - previous) for previous in keep):
            keep.append(point)
    return keep


def matching(edges):
    used = set()
    result = []
    for u, v in edges:
        assert square(u - v)
        if u not in used and v not in used:
            used.update((u, v))
            result.append((u, v))
    return result


def norm_list_fixture(quadratic, q, n):
    a, c, e, b, h = quadratic
    width, prime, nu = n // q, 101, 2
    assert pow(nu, (prime - 1) // 2, prime) == prime - 1
    if e == 0:
        assert a > 0
        left, right, sign = signed_subinterval(2 * a, b, width)
        z0 = 1 if a % 2 == 0 else a + 1
        modulus = 2 * a
        residue = b * pow(sign * z0 * z0 - a, -1, modulus) % modulus
        d = crt(residue, modulus, nu, prime)
        if d < q:
            d += modulus * prime
        full_roots = find_roots(sign * d, d * a + b, modulus, left, right,
                                crt(z0, modulus, 0, prime), modulus * prime)
        base_points = [(d * (sign * z * z - a) - b) // modulus for z in full_roots[:120]]
        selected = thin(base_points)
        x_support = selected + [x + d for x in selected]
        y_support = [0]
        pairs = [((x, 0), (x + d, 0)) for x in selected]
    else:
        left, right, sign = signed_subinterval(e, b, width)
        modulus = abs(e)
        z0 = next(z for z in range(modulus) if gcd(sign * z * z - a, modulus) == 1)
        residue = b * pow(sign * z0 * z0 - a, -1, modulus) % modulus
        d = crt(residue, modulus, nu, prime)
        if d < q:
            d += modulus * prime
        period = modulus // gcd(2 * a, modulus)
        x = next(u for u in (0, period, 2 * period)
                 if c or (e * u + h and e * (u + d) + h))
        full_roots = find_roots(sign * d, d * a + b + 2 * a * x, e, left, right, z0, modulus)
        base_points = [(d * (sign * z * z - a) - b - 2 * a * x) // e for z in full_roots[:120]]
        selected = thin(base_points)
        x_support, y_support = [x, x + d], selected
        pairs = [((x, y), (x + d, y)) for y in selected]

    assert len(full_roots) >= 30 and selected
    for support in (x_support, y_support):
        assert all(0 <= x < width for x in support)
        assert not any(square(x - y) for x, y in combinations(support, 2))
    edges = [(value(quadratic, *u), value(quadratic, *v)) for u, v in pairs]
    assert 7 * len(matching(edges)) >= len(edges)
    return len(edges)


def exact_seed(width):
    _, cliques, exists = clique_search(width)
    universe = (1 << width) - 1
    size = 1
    while exists(universe, size + 1):
        size += 1
    mask = next(cliques(universe, size))
    return [x for x in range(width) if mask >> x & 1]


def structured_fixtures():
    seed = exact_seed(13)
    other = exact_seed(21)
    x_set = [4 * x + 2 for x in seed]
    first = x_set + [4 * x for x in x_set]
    assert not any(square(x - y) for x, y in combinations(first, 2))
    edges = [(15 * x * x + 409 * y, 15 * (4 * x) ** 2 + 409 * y)
             for x in x_set for y in other]
    image = {15 * x * x + 409 * y for x in first for y in other}
    assert len(image) == len(first) * len(other) == 2 * len(matching(edges))

    first = exact_seed(26)
    centres = Counter(4 * x - x2 for x in first for x2 in first if x != x2)
    z, count = centres.most_common(1)[0]
    assert count * 5 * 26 >= len(first) * (len(first) - 1)
    candidates = [(x, 4 * x - z) for x in first if 4 * x - z in first and 3 * x != z]
    output = lambda x, y: 15 * x * x - 10 * z * x + 53 * y
    edges = [(output(x, y), output(x2, y)) for x, x2 in candidates for y in first]
    assert len(matching(edges)) * 15 >= len(edges)
    return len(image), len(matching(edges))


def main():
    tested = 0
    for q in (1, 25):
        n = 10**14 * q**3
        for a, c, e, b, h in ((q, 0, 0, n, 0), (2 * q, q, 0, -n, 37),
                              (0, 0, q, -n, 0), (q, q, -3 * q, n, -n)):
            tested += norm_list_fixture((a, c, e, b, h), q, n)
    size, adaptive = structured_fixtures()
    print(f"{tested} quadratic-list square edges after exact thinning and matching checks")
    print(f"Structured perfect matching on {size} distinct values; exact-seed adaptive matching of {adaptive} edges")


if __name__ == "__main__":
    main()
