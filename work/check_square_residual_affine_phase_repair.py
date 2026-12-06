"""Check actual square-root residual repairs and a complete affine-product fixture."""

from itertools import combinations
from math import isqrt

from check_first_square_capacity_increment import clique_search


def square(n):
    return n > 0 and isqrt(n) ** 2 == n


def roots_between(low, high):
    if high < 1:
        return []
    low = max(low, 1)
    lower = isqrt(low)
    lower += lower**2 < low
    return list(range(lower, isqrt(high) + 1))


def correction(center):
    lower = isqrt(center)
    r = min((lower, lower + 1), key=lambda root: (abs(center - root**2), root))
    offset = center - r**2
    remaining = abs(offset)
    maximum = isqrt(r)
    s = min(range(1, maximum + 1), key=lambda root: (abs(remaining - root**2), root))
    sign = -1 if offset < 0 else 1
    return r, s, sign * s**2 - offset


def check_local_repairs():
    checked = 0
    for width in range(2, 45):
        for root in range(width + 1, width + 16):
            for error in range(-root + 1, root + 1):
                centre = root**2 + error
                r, s, delta = correction(centre)
                assert r == root
                assert s > 0 and s**2 <= r
                assert max(0, abs(delta) - 1) ** 2 <= 4 * r
                repaired = centre + delta
                actual_roots = roots_between(repaired - width + 1, repaired + width - 1)
                assert set(actual_roots) <= {r}
                assert square(abs(repaired - r**2))
                checked += 1
    return checked


def check_complete_exact_inputs():
    low = (0, 3, 5, 8, 10)
    high = (0, 2, 5, 7, 10, 12)
    width, coefficient, radius = 11, 68, 1
    phases = dict(zip(high, (1, 0, 1, 0, 1, 0)))
    _, _, extendable = clique_search(13)
    for n, seed in ((11, low), (13, high)):
        assert not any(square(y - x) for x, y in combinations(seed, 2))
        assert not extendable((1 << n) - 1, len(seed) + 1)

    difference_set = {a - b for a in low for b in low}
    potential = original_high_pairs = 0
    for b, b_prime in combinations(high, 2):
        centre = coefficient * (b_prime - b)
        wide = width - 1 + 2 * radius
        original_high_pairs += any(root**2 - centre in difference_set
                                   for root in roots_between(centre - wide, centre + wide))
        if not roots_between(centre - wide, centre + wide):
            continue
        r, _, delta = correction(centre)
        assert r > width
        assert phases[b_prime] - phases[b] == delta
        potential += 1
    assert potential == 9 and original_high_pairs == 7

    original = [a + coefficient * b for b in high for a in low]
    repaired = [a + coefficient * b + phases[b] for b in high for a in low]
    edge_count = sum(square(abs(x - y)) for x, y in combinations(original, 2))
    assert len(set(repaired)) == len(low) * len(high) == 30 and max(repaired) == 826
    assert not any(square(abs(x - y)) for x, y in combinations(repaired, 2))
    return potential, original_high_pairs, edge_count


def check_sharp_phases_and_squareclasses():
    sharp = 0
    for k in range(1, 102, 4):
        e = k * (k + 1)
        a = 2 * k
        r = e + a * (a + 1)
        m, h, width = r - a, r + a + 1, 3 * e
        assert h % 4 == 3 and m * h == r**2 + e
        for delta in range(-k + 1, k):
            assert not square(e + delta) and 2 * (e + delta) <= width
            sharp += 1
        target = m * h - k
        assert target == r**2 + k**2
        assert set(roots_between(target - width + 1, target + width - 1)) <= {r}

    class_edges = 0
    for c, q, width in ((29, 1, 18), (31, 2, 22), (101, 1, 40)):
        coefficient = c * q * q
        high = [c * t for t in (0, 1, 4, 9)]
        assert not any(square(y - x) for x, y in combinations(high, 2))
        for x, y in combinations(high, 2):
            d = (y - x) // c
            if not square(d):
                continue
            k = isqrt(d)
            centre = coefficient * (y - x) + y // c - x // c
            r = c * q * k
            assert centre == r**2 + k**2
            assert set(roots_between(centre - width + 1, centre + width - 1)) <= {r}
            class_edges += 1
    return sharp, class_edges


def main():
    local = check_local_repairs()
    potential, active, edges = check_complete_exact_inputs()
    sharp, class_edges = check_sharp_phases_and_squareclasses()
    print(f'{local} isolated-root repairs, {sharp} sharpness phase checks, '
          f'{class_edges} whole-squareclass repairs.')
    print(f'Complete exact fixture: {potential} potential row edges, {active} active high pairs, '
          f'{edges} actual unshifted square edges and zero among the 435 repaired pairs.')


if __name__ == '__main__':
    main()
