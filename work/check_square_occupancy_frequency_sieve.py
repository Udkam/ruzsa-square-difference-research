"""Integer checks for the frequency groups of square-step point occupancy."""

from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import islice
from math import gcd, isqrt

from check_first_square_capacity_increment import clique_search
from check_square_window_mass_concentration import optimum


@cache
def divisors(n):
    return tuple(d for d in range(1, n + 1) if n % d == 0)


@cache
def mobius(n):
    return 1 if n == 1 else -sum(mobius(d) for d in divisors(n) if d < n)


@cache
def ramanujan(denominator, difference):
    return sum(d * mobius(denominator // d)
               for d in divisors(gcd(denominator, difference)))


def frequency_energies(points, max_root):
    differences = Counter(abs(x - y) for x in points for y in points)
    energies = {0: 0}
    collisions = {}
    for root in range(1, max_root + 1):
        step = root * root
        collisions[root] = sum(n * n for n in Counter(x % step for x in points).values())
        energies[root] = (step * collisions[root]
                          - sum(energies[d] for d in divisors(root) if d < root))
        # Sum primitive-frequency energies over all denominators whose least
        # square multiple is root^2, using the independent Ramanujan formula.
        primitive = [d for d in divisors(step)
                     if all(k * k % d for k in range(1, root))]
        direct = sum(count * ramanujan(d, diff) for d in primitive
                     for diff, count in differences.items())
        assert energies[root] == direct >= 0
    return energies, collisions


def point_total(points, n, width, root):
    step = root * root
    best = dict.fromkeys(points, 0)
    for offset in range(n - (width - 1) * step):
        occupants = [x for x in range(offset, offset + width * step, step) if x in points]
        for x in occupants:
            best[x] = max(best[x], len(occupants))
    return sum(best.values())


def check_sample(points, n):
    energies, collisions = frequency_energies(points, 15)
    bands = 0
    for q0 in (1, 2, 4, 8):
        roots = range(q0, q0 * 2)
        weighted = sum(Fraction(energies[d], q * q) for q in roots for d in divisors(q))
        assert weighted == sum(collisions[q] for q in roots)
        envelope = sum(Fraction(2 * energies[h], q0 * h) for h in range(1, 2 * q0))
        assert weighted <= envelope
        for width in (2, 3, 5, 8):
            direct = sum(point_total(points, n, width, q) for q in roots)
            assert direct <= weighted
            bands += 1
    return bands


def main():
    exact = 0
    checked = 0
    for n in (17, 23, 35, 46):
        _, cliques, _ = clique_search(n)
        for mask in islice(cliques((1 << n) - 1, optimum(n)), 12):
            points = {x for x in range(n) if mask >> x & 1}
            checked += check_sample(points, n)
            exact += 1
    # A large square-dilate and a heterogeneous thin host give nontrivial
    # windows even for the upper bands. The Fourier identities hold for both.
    seed = {0, 2, 5, 7, 10, 12, 15, 17, 20, 22}
    assert all(isqrt(x - y) ** 2 != x - y for x in seed for y in seed if x > y)
    large = {49 * x + 1 for x in seed}
    checked += check_sample(large, 1150)
    checked += check_sample({0, 3, 5, 8, 11}, 200)
    print(f'{exact} exact extremizers and 2 other square-free hosts; '
          f'{checked} point/window/band checks; all frequency groups agreed exactly.')


if __name__ == '__main__':
    main()
