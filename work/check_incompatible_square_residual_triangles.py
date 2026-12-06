"""Verify an exact triangle and the integer parameters for its large-scale analogue."""

from itertools import combinations, product
from math import isqrt

from check_first_square_capacity_increment import clique_search


def square(value):
    return value > 0 and isqrt(value)**2 == value


def check_exact_triangle():
    low = (0, 6, 12, 14, 17, 19, 24, 27, 29, 32)
    high = (0, 6, 11, 14, 19, 24, 29, 41, 43, 46, 48, 51, 53, 56, 58, 61)
    labels = (0, 29, 58)
    coefficient, radius = 64, 3
    _, _, exists = clique_search(62)
    for seed, width in ((low, 33), (high, 62)):
        assert not any(square(b - a) for a, b in combinations(seed, 2))
        assert not exists((1 << width) - 1, len(seed) + 1)
    assert set(labels) <= set(high)

    pair_indexes = ((0, 1), (1, 2), (0, 2))
    differences = {b - a for a in low for b in low}
    menus, roots, errors = [], [], []
    for left, right in pair_indexes:
        center = coefficient * (labels[right] - labels[left])
        span = max(low) - min(low) + 2 * radius
        band = tuple(root for root in range(1, isqrt(center + span) + 1)
                     if abs(root**2 - center) <= span)
        assert len(band) == 1
        root, = band
        error = center - root**2
        roots.append(root)
        errors.append(error)
        menu = {delta for delta in range(-2 * radius, 2 * radius + 1)
                if -error - delta not in differences}
        assert menu == {delta for delta in range(-2 * radius, 2 * radius + 1)
                        if square(abs(error + delta))}
        menus.append(menu)
    assert roots == [43, 43, 61] and errors == [7, 7, -9]
    assert menus == [{-6, -3, 2}, {-6, -3, 2}, {0, 5}]
    assert not any(d1 + d2 == d3 for d1, d2, d3 in product(*menus))

    edge_counts = []
    for phases in product(range(-radius, radius + 1), repeat=len(labels)):
        rows = [tuple(a + coefficient * b + shift for a in low)
                for b, shift in zip(labels, phases)]
        edge_counts.append(sum(square(y - x) for i, j in pair_indexes
                               for x in rows[i] for y in rows[j]))
    assert min(edge_counts) > 0 and len(edge_counts) == 343
    return len(edge_counts), min(edge_counts)


def check_large_parameters():
    residues = {n*n % 8 for n in range(8)}
    assert all((a + b + c) % 8 != 7 for a, b, c in product(residues, repeat=3))
    p, q = 1, 1
    passed = 0
    for index in range(1, 23):
        p, q = 3*p + 4*q, 2*p + 3*q
        assert p*p - 2*q*q == -1 and p % 2 == q % 2 == 1
        if index < 9:
            continue
        r, s = q + 48, p + 68
        a = isqrt(109*r // 120)
        a -= (a - (2 - r)) % 4
        width, radius = r // 2, r // 240
        coefficient, gap = r - a, r + a + 1
        defect = s*s - 2*r*r
        error = coefficient * gap - r*r
        far_error = 2*error - defect
        assert 10*defect >= 3*r and 5*defect <= 2*r
        assert 12*error >= r and 10*error <= r
        assert gap % 4 == 3 and coefficient > width + 2*radius
        assert 2*radius < error and 2*radius < -far_error
        assert 2*(max(error, -far_error) + 2*radius) <= width
        for root, residual in ((r, error), (s, far_error)):
            assert 2*root - 1 - abs(residual) - 2*radius > width - 1
            target = abs(residual)
            lo = isqrt(target - radius - 1) + 1
            hi = isqrt(target + radius)
            assert hi - lo >= 1
        passed += 1
    return passed


if __name__ == '__main__':
    phases, minimum = check_exact_triangle()
    cases = check_large_parameters()
    print(f'{phases} exact-host phase triples, each leaving at least {minimum} true square edges.')
    print(f'{cases} explicit large Pell parameter checks passed.')
