"""Finite checks for CRT operator comparison and common coarse-residue deletion."""

from cmath import exp
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import gcd, isqrt, log, sqrt, tau
from random import Random

from check_endpoint_concatenation_by_square_root_phase import root_offsets
from check_stable_thin_wing_square_cuts import exact_intervals


def averaged_phase(frequency, modulus, roots):
    return sum(exp(tau * 1j * ((frequency * root * root) % modulus) / modulus)
               for root in roots) / len(roots)


def operator_error(small, prime, roots):
    modulus = small * prime
    return max(
        abs(averaged_phase(a, modulus, roots) -
            (averaged_phase(a // prime, small, range(small)) if a % prime == 0 else 0))
        for a in range(modulus)
    )


def minimum_cover(weights, edges):
    best = sum(weights)
    for covered in range(1 << len(weights)):
        if all((covered >> u) & 1 or (covered >> v) & 1 for u, v in edges):
            best = min(best, sum(weight for i, weight in enumerate(weights) if (covered >> i) & 1))
    return best


def conditioned_variation(points, small, prime, shift):
    counts = Counter((x + shift) % (small * prime) for x in points)
    low_counts = Counter((x + shift) % small for x in points)
    return sum(
        abs(prime * counts[r] - low_counts[r % small])
        for r in range(small * prime)
    ) / (2 * prime * len(points))


def check_fixture(seed):
    small, prime = 2, 3
    modulus = small * prime
    origins = (0, 18 ** 2, 30 ** 2)
    phases = (0, 2, 4)
    width = 73
    selected = [
        [start + x for x in seed if (start + x) % modulus == phase]
        for start, phase in zip(origins, phases)
    ]
    assert all(selected)
    mass = [Fraction(sum(x % small == phase % small for x in seed), prime * len(seed))
            for phase in phases]
    for i, j in combinations(range(3), 2):
        gap = origins[j] - origins[i]
        root = isqrt(gap)
        assert root * root == gap and root % modulus == 0
        roots = sorted(root_offsets(gap, width, root))
        assert roots == list(range(roots[0], roots[-1] + 1))
        assert all((phases[j] - phases[i] - t * t) % modulus for t in roots)
        assert all(isqrt(y - x) ** 2 != y - x for x, y in product(selected[i], selected[j]))
        error = operator_error(small, prime, roots)
        assert mass[i] * mass[j] <= error * small * sqrt(float(mass[i] * mass[j])) + 1e-10

    assert len({phase % small for phase in phases}) == 1
    cover = minimum_cover(mass, list(combinations(range(3), 2)))
    assert cover == sum(mass) - max(mass)
    return list(map(len, selected)), cover


def main():
    _, hosts = exact_intervals(73)
    completion_checks = invariance_checks = 0
    for small, prime in product((1, 2, 3, 4, 6), (5, 11, 17, 29)):
        assert gcd(small, prime) == 1
        modulus = small * prime
        for start, length in ((-9, 5), (2, modulus - 1), (-13, 2 * modulus + 9),
                              (23, 7 * modulus + 3)):
            roots = range(start, start + length)
            explicit_bound = 2 * sqrt(modulus) * (2 + log(2 * modulus)) / length + 1 / sqrt(prime)
            assert operator_error(small, prime, roots) <= explicit_bound + 1e-10
            completion_checks += 1
        for width in (27, 49, 73):
            baseline = conditioned_variation(hosts[width], small, prime, 0)
            for shift in (-123, -7, 19, 87):
                assert conditioned_variation(hosts[width], small, prime, shift) == baseline
                invariance_checks += 1

    random = Random(190)
    graph_checks = 0
    for order in range(2, 9):
        all_edges = list(combinations(range(order), 2))
        for _ in range(30):
            weights = [Fraction(random.randrange(7), 7) for _ in range(order)]
            edges = [edge for edge in all_edges if random.randrange(3) != 0]
            cover = minimum_cover(weights, edges)
            edge_products = sum(weights[u] * weights[v] for u, v in edges)
            assert cover * cover <= 4 * order * edge_products
            independence = order - minimum_cover([1] * order, edges)
            assert sum(weights) ** 2 <= independence * (
                sum(weight ** 2 for weight in weights) + 2 * edge_products
            )
            graph_checks += 1

    sizes, fixture_cover = check_fixture(hosts[73])
    print(f"{completion_checks} operator completions, {invariance_checks} conditional-variation checks")
    print(f"{graph_checks} exact weighted covers, three real retained sizes {sizes}, "
          f"coarse reference deletion {fixture_cover}")


if __name__ == "__main__":
    main()
