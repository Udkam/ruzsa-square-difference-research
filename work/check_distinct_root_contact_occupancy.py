from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from math import ceil, gcd, isqrt, lcm, prod
from random import Random

from check_stable_thin_wing_square_cuts import exact_intervals


def legal(points):
    return all(isqrt(y - x) ** 2 != y - x for x, y in combinations(sorted(points), 2))


def fibre_weights(points, roots):
    return {
        q: Counter(x % (q * q) for x in points)
        for q in roots
    }


def joint(points, roots, common, joint_cap):
    assert all(gcd(q, r) == common for q, r in combinations(roots, 2))
    counts = fibre_weights(points, roots)
    numerator = sum(prod(counts[q][x % (q * q)] for q in roots) for x in points)
    common_counts = Counter(x % (common * common) for x in points)
    assert numerator <= joint_cap * sum(size ** len(roots) for size in common_counts.values())
    return counts


def ordered_products(points, roots, counts):
    size = len(points)
    weight_cap = max(count for counts_q in counts.values() for count in counts_q.values())
    scores = [tuple(counts[q][x % (q * q)] for q in roots) for x in points]
    total = sum(sum(score) for score in scores)
    checked = 0
    for order in range(2, len(roots) + 1):
        tuples = list(permutations(range(len(roots)), order))
        measured = 0
        for score in scores:
            point_sum = sum(prod(score[i] for i in indices) for indices in tuples)
            assert point_sum >= max(0, sum(score) - weight_cap * (order - 1)) ** order
            measured += point_sum
        assert measured * size ** (order - 1) >= max(0, total - size * weight_cap * (order - 1)) ** order
        checked += 1
    return checked


def small_exact_checks(capacities, hosts):
    crt_checks = moment_checks = 0
    for width in range(7, 65, 3):
        for common in (1, 2, 3, 6):
            roots = tuple(common * p for p in (2, 3, 5, 7))
            points = hosts[width]
            size_cap = capacities[(width + lcm(*roots) ** 2 - 1) // lcm(*roots) ** 2]
            counts = joint(points, roots, common, size_cap)
            moment_checks += ordered_products(points, roots, counts)
            for order in (2, 3, 4):
                for root_set in combinations(roots, order):
                    period = lcm(*root_set) ** 2
                    joint(points, root_set, common, capacities[(width + period - 1) // period])
                    crt_checks += 1
    return crt_checks, moment_checks


def physical_crt_checks(capacities, hosts):
    rng = Random(197)
    checked = strict = 0
    for common, residues in ((1, (0,)), (2, (0, 2)), (3, (0, 3, 6)), (6, (0, 18))):
        for primes in ((2, 3), (3, 5, 7), (2, 3, 5, 7)):
            roots = tuple(common * prime for prime in primes)
            moduli = [prime * prime for prime in primes]
            period = prod(moduli)
            coeffs = [(period // m) * pow(period // m, -1, m) for m in moduli]
            labels = list(product(*(range(prime) for prime in primes)))
            lifted = {
                axes: sum(p * pos * coeff for p, pos, coeff in zip(primes, axes, coeffs)) % period
                for axes in labels
            }
            scale = common * common
            for seed_width in (7, 12, 29, 43):
                seed = hosts[seed_width]
                row_size = min(len(labels), 12)
                points = {
                    a + scale * (lifted[axes] + period * z)
                    for a in residues
                    for axes in rng.sample(labels, row_size)
                    for z in seed
                    if rng.randrange(5)
                }
                assert points and legal(points)
                counts = joint(points, roots, common, capacities[seed_width])
                checked += 1 + ordered_products(points, roots, counts)
                sizes = Counter(x % scale for x in points)
                if len(set(sizes.values())) > 1:
                    assert sum(size ** len(roots) for size in sizes.values()) < len(points) * max(sizes.values()) ** (len(roots) - 1)
                    strict += 1
    return checked, strict


def curvature_algebra():
    checked = 0
    for j, h, slope in product((512, 1024, 2048), (12, Fraction(25, 2), 48, Fraction(201, 2)), (Fraction(3, 4), Fraction(5, 6), 1)):
        radius = j // 4
        omega = Fraction(1, j * j)
        for order in range(2, (radius - 6) // h + 1):
            a = ceil(h + 5)
            b = ceil(5 - (order - 1) * h)
            assert max(abs(a), abs(b)) <= radius
            assert (order - 1) * a + b <= 6 * order
            assert 4 * ((order - 1) * a * a + b * b) >= order * (order - 1) * h * h

            def contact_upper(offset):
                return slope * offset - omega * offset * offset / 2

            assert (order - 1) * contact_upper(a) + contact_upper(b) <= (
                6 * slope * order - omega * h * h * order * (order - 1) / 8
            )
            checked += 1
    return checked


def one_root_examples(capacities, hosts):
    checked = 0
    for prime, width in product((2, 3, 5, 7, 11), (7, 15, 27, 39, 64)):
        true_seed = hosts[width]
        points = {prime * residue + prime * prime * z for residue in range(prime) for z in true_seed}
        assert legal(points)
        size = len(points)
        middle = capacities[width]
        assert size == prime * middle and max(points) < prime * prime * width
        roots = (2, 3, 5, 7, 11, 13)
        counts = fibre_weights(points, roots)
        assert sum(count * count for count in counts[prime].values()) == size * middle
        for other in roots:
            if other == prime:
                continue
            cap = capacities[(width + other * other - 1) // (other * other)]
            assert max(counts[other].values()) <= prime * cap
            checked += 1
    return checked


def crossing_endpoint_roundings():
    checked = 0
    for radius in range(1, 19):
        j = 3 * radius + 5
        width = 2 * radius
        root_min = 1 << radius
        allowed = range(radius + radius % 2, 2 * radius + 1, 2)
        for common in range(1, 1 + isqrt(root_min)):
            right = ceil(Fraction(1 << (j + width), common * common))
            left = common * common * (1 << (j - width))
            assert any(
                max(Fraction(right, 1 << (j + even_width)), 1)
                * max(Fraction(left, 1 << (j - even_width)), 1) <= 4
                for even_width in allowed
            )
            checked += 1
    return checked


def nonuniform_root_measures():
    checked = 0
    roots = tuple(range(5))
    for seed in range(1, 33):
        scores = [((seed + 1) * (q + 1) % 13) + 1 for q in roots]
        mu = [Fraction(score, sum(scores)) for score in scores]
        rows = [
            [Fraction(((x + 2) * (q + 3) + seed * (x + q + 1)) % 17, 16)
             for q in roots]
            for x in range(9)
        ]
        mean = sum(sum(mu[q] * row[q] for q in roots) for row in rows) / len(rows)
        for order in range(2, len(roots) + 1):
            joint_bound = max(
                sum(prod(row[q] for q in choices) for row in rows) / len(rows)
                for choices in permutations(roots, order)
            )
            assert max(0, mean - (order - 1) * max(mu)) ** order <= joint_bound
            checked += 1
    return checked


if __name__ == "__main__":
    capacities, hosts = exact_intervals(64)
    crt, moments = small_exact_checks(capacities, hosts)
    lifted, strict = physical_crt_checks(capacities, hosts)
    print(f"{crt} exact finite CRT inequalities and {moments} ordered-moment checks on true maxima")
    print(f"{lifted} CRT and ordered-moment checks on legal lifted hosts, with {strict} strict shared-fibre improvements")
    print(f"{curvature_algebra()} rational checks of the endpoint contact algebra")
    print(f"{one_root_examples(capacities, hosts)} comparisons against the planted single-prime examples")
    print(f"{crossing_endpoint_roundings()} exact rational dyadic endpoint roundings")
    print(f"{nonuniform_root_measures()} exact checks on synthetic nonuniform root measures")
