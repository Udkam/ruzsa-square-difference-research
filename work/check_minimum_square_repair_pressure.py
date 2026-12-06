"""Exhaustive checks of the minimum-repair pressure on actual square windows."""

from collections import Counter
from fractions import Fraction
from itertools import product

from check_rare_square_tail_pressure import adjacent, independent_sets, partition
from check_sparse_phase_matching_certificates import certified_matching


def check_layout(n, m, shift):
    left = tuple(range(n))
    right = tuple(range(shift, shift + m))
    repair_by_size = Counter()
    single_edges = Counter()
    single_extensions = Counter()
    hard = []
    for a, b in product(independent_sets(left), independent_sets(right)):
        edges = {(x, y) for x in a for y in b if adjacent(x, y)}
        points = a + b
        size = len(points)
        repairs = len(certified_matching(set(a), set(b), edges))
        repair_by_size[repairs, size] += 1
        if len(edges) == 1:
            single_edges[size] += 1
        if not edges:
            hard.append((a, b))
            for shore, local, other in ((left, a, b), (right, b, a)):
                for x in shore:
                    if (x not in local
                            and all(not adjacent(x, y) for y in local)
                            and any(adjacent(x, y) for y in other)):
                        single_extensions[size + 1] += 1

    for k in range(n + m + 1):
        assert single_extensions[k] == repair_by_size[1, k] + single_edges[k]
    assert sum(repair_by_size.values()) == sum(
        1 for _ in independent_sets(left)) * sum(1 for _ in independent_sets(right))

    def soft(z, t):
        return sum(multiplicity * z**size * t**cost
                   for (cost, size), multiplicity in repair_by_size.items())

    checks = 0
    for z, t in product((Fraction(1, 2), Fraction(1), Fraction(16)),
                        (Fraction(0), Fraction(1, 5), Fraction(1, 2), Fraction(1))):
        hard_weight = soft(z, 0)
        block_weight = partition(left, z*t) * partition(right, z*t)
        value = soft(z, t)
        assert max(hard_weight, block_weight) <= value <= hard_weight * block_weight

        augmentations = Fraction(0)
        for a, b in hard:
            available_left = tuple(x for x in left if x not in a
                                   and all(not adjacent(x, y) for y in a))
            available_right = tuple(x for x in right if x not in b
                                    and all(not adjacent(x, y) for y in b))
            augmentations += (z**(len(a) + len(b)) * partition(available_left, z*t)
                              * partition(available_right, z*t))
        assert value <= augmentations <= soft(z*(1+t), 1 - (1+t)**(-2))
        checks += 1
    return checks, repair_by_size


def main():
    tests = 0
    cases = 0
    for n, m in product(range(2, 10), repeat=2):
        for shift in (n, n+1, 2*n):
            checks, coefficients = check_layout(n, m, shift)
            tests += checks
            cases += sum(coefficients.values())
            if (n, m, shift) == (3, 3, 4):
                values = [sum(count * 16**size for (cost, size), count in coefficients.items()
                              if cost == j) for j in range(3)]
                assert values == [10337, 17152, 65536]
                assert values[1]**2 < values[0]*values[2]
                print(f"Actual two-window failure of log-concavity: {values}")
    print(f"{cases} ordered configurations and {tests} exact rational inequalities passed.")


if __name__ == "__main__":
    main()
