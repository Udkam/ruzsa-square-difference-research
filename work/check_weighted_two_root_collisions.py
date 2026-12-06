from collections import defaultdict
from fractions import Fraction
from itertools import combinations, permutations, product
from math import gcd, isqrt, lcm
from random import Random


def has_square_difference(x, y):
    difference = abs(x - y)
    return difference > 0 and isqrt(difference) ** 2 == difference


def fibre_masses(weights, modulus):
    masses = defaultdict(Fraction)
    for x, weight in weights.items():
        masses[x % modulus] += weight
    return masses


def triples(points, left_root, right_root):
    left_modulus, right_modulus = left_root**2, right_root**2
    return (
        (x, y, z)
        for x, y, z in product(points, repeat=3)
        if (x - y) % left_modulus == 0 and (x - z) % right_modulus == 0
    )


def verify_candidates():
    random = Random(261126)
    graph_count = pair_count = forbidden_triples = 0
    for container in (36, 65, 121, 250):
        for _ in range(12):
            anchor = random.randrange(container)
            nearby = {
                x
                for x in range(container)
                if (x - anchor) % 4 == 0 or (x - anchor) % 9 == 0
            }
            points = tuple(sorted(random.sample(sorted(nearby), 6) + [anchor]))
            points = tuple(sorted(set(points)))
            graph_count += 1
            neighbors = {
                x: {y for y in points if has_square_difference(x, y)}
                for x in points
            }
            weights = {
                x: Fraction(1, 1 + len(neighbors[x])) for x in points
            }
            total_mass = sum(weights.values())
            realized = set()
            for order in permutations(points):
                ranks = {x: i for i, x in enumerate(order)}
                retained = frozenset(
                    x for x in order
                    if all(ranks[x] < ranks[y] for y in neighbors[x])
                )
                assert retained and all(not neighbors[x] & retained for x in retained)
                realized.add(retained)

            for left_root, right_root in ((2, 3), (3, 2), (2, 4), (3, 6)):
                left = fibre_masses(weights, left_root**2)
                right = fibre_masses(weights, right_root**2)
                common_modulus = gcd(left_root, right_root) ** 2
                common = fibre_masses(weights, common_modulus)
                joint = fibre_masses(weights, lcm(left_root, right_root) ** 2)
                consistent_marginals = sum(
                    left_mass * right_mass
                    for left_class, left_mass in left.items()
                    for right_class, right_mass in right.items()
                    if (left_class - right_class) % common_modulus == 0
                )
                assert consistent_marginals == sum(mass**2 for mass in common.values())
                all_weight = allowed_weight = Fraction(0)
                for x, y, z in triples(points, left_root, right_root):
                    contribution = weights[x] * weights[y] * weights[z]
                    all_weight += contribution
                    if all(not has_square_difference(v, w) for v, w in combinations((x, y, z), 2)):
                        allowed_weight += contribution
                    else:
                        forbidden_triples += 1
                assert all_weight == sum(
                    weights[x] * left[x % (left_root**2)] * right[x % (right_root**2)]
                    for x in points
                )
                assert all_weight <= max(joint.values()) * consistent_marginals
                witness = max(
                    Fraction(sum(1 for _ in triples(s, left_root, right_root)), len(s))
                    for s in realized
                )
                assert witness >= allowed_weight / total_mass
                pair_count += 1
    assert forbidden_triples > 0
    print(f"{graph_count} candidates, {pair_count} rational root-pair checks, "
          f"{forbidden_triples} rejected square-conflict triples")


if __name__ == "__main__":
    verify_candidates()
