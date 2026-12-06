"""Check exact roots, simultaneous repair menus, and planted integer triangles."""

from itertools import combinations
from math import isqrt

from check_first_square_capacity_increment import clique_search
from check_square_residual_affine_phase_repair import correction, roots_between, square


def template(scale):
    first = 81 * scale // 47 + 15
    second = 144 * scale // 47 - 1
    return first, second, first + second


def check_triangle(scale):
    width, coefficient = 8 * scale, 47 * scale
    radius = scale // 4
    gaps = template(scale)
    roots = (9 * scale + 39, 12 * scale - 2, 15 * scale + 22)
    errors = [coefficient * gap - root**2 for gap, root in zip(gaps, roots)]
    assert [gap % 4 for gap in gaps] == [3, 3, 2]
    assert all(scale // 2 < gap < 5 * scale for gap in gaps)
    assert errors == [3 * scale - 1521, scale - 4, -2 * scale - 484]
    assert (errors[0] + errors[1] - errors[2]) % 8 == 7

    menus = []
    for gap, root, error in zip(gaps, roots, errors):
        assert abs(error) > radius and abs(error) + radius <= width // 2
        centre = coefficient * gap
        possible_roots = roots_between(centre - radius - width + 1,
                                       centre + radius + width - 1)
        assert possible_roots == [root]
        menu = {delta for delta in range(-radius, radius + 1)
                if square(abs(error + delta))}
        repaired_root, _, chosen = correction(centre)
        assert repaired_root == root and chosen in menu
        assert chosen**2 <= 36 * width
        menus.append(menu)

    tested_pairs = 0
    left, middle, right = menus
    for first in left:
        for second in middle:
            total = first + second
            if abs(total) > radius:
                continue
            assert total not in right
            residual = errors[2] + total
            assert 1 <= abs(residual) <= width // 2 and not square(abs(residual))
            # With the low witness {0, |residual|}, an actual square remains.
            assert coefficient * gaps[2] + total + abs(residual) == roots[2]**2
            tested_pairs += 1

    upper_phases = (0, 9 - 705 * scale, 25 - 658 * scale)
    upper_centres = [coefficient * b + phase
                     for b, phase in zip((0, gaps[0], gaps[2]), upper_phases)]
    upper_gaps = [upper_centres[j] - upper_centres[i] for i, j in ((0, 1), (1, 2), (0, 2))]
    for gap, root, residual in zip(upper_gaps, (9 * scale, 12 * scale, 15 * scale), (9, 16, 25)):
        assert gap == root**2 + residual and square(residual) and gap >= width
        assert roots_between(gap - width + 1, gap + width - 1) == [root]
    return tested_pairs


def check_planting():
    scale, modulus, offset = 1880, 5, 3
    width = 8 * scale
    seed_width = scale // (8 * modulus**2)
    seed = (0, 2, 5, 7)
    assert max(seed) < seed_width
    _, _, extendable = clique_search(seed_width)
    assert not extendable((1 << seed_width) - 1, len(seed) + 1)
    assert all(not square(y - x) for x, y in combinations(seed, 2))

    first, _, third = template(scale)
    planted = tuple(tuple(offset + role + 4 * modulus**2 * point
                          for role in (0, first, third)) for point in seed)
    sites = sorted(site for triangle in planted for site in triangle)
    assert len(sites) == len(set(sites)) == 3 * len(seed)
    assert 0 <= sites[0] <= sites[-1] < width
    assert all(not square(y - x) for x, y in combinations(sites, 2))
    return len(planted)


if __name__ == "__main__":
    scales = [376 * j for j in range(2, 35)]
    pairs = sum(check_triangle(scale) for scale in scales)
    triangles = check_planting()
    print(f"Verified {len(scales)} scales, {pairs} in-span menu pairings, and {triangles} real planted triangles.")
