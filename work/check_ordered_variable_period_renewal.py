"""Check interval packing and actual inversion counts for variable periods."""

from collections import defaultdict
from fractions import Fraction
from itertools import combinations, islice
from math import gcd, isqrt

from check_first_square_capacity_increment import clique_search


def squarefree_kernel(value):
    square_part = max(root for root in range(1, isqrt(value) + 1) if value % root**2 == 0)
    return value // square_part**2


def is_square(value):
    return isqrt(value)**2 == value


def is_modular_square(value, modulus):
    return any(root**2 % modulus == value % modulus for root in range(modulus))


def finite_capacity(limit):
    _, cliques, extendable = clique_search(limit)
    sizes = [0]
    seeds = [()]
    for width in range(1, limit + 1):
        allowed = (1 << width) - 1
        size = sizes[-1] + int(extendable(allowed, sizes[-1] + 1))
        sizes.append(size)
        witness = next(cliques(allowed, size))
        seeds.append(tuple(x for x in range(width) if witness & (1 << x)))
    return sizes, seeds, cliques


def check_packing(seeds):
    half = Fraction(1, 2)
    tenth = Fraction(1, 10)
    third = Fraction(1, 3)
    examples = (
        ((0, 3, 0, half), (2, 3, half, 1)),
        ((0, 3, 0, half), (2, 6, half, 1)),
        ((0, 5, 0, 1 - tenth), (2, 10, third, 1)),
        ((0, 21, 0, half), (8, 42, third, 1 - tenth), (14, 42, 1 - tenth, 1)),
    )
    comparisons = 0
    for branches in examples:
        for i, (residue, modulus, lower, upper) in enumerate(branches):
            for j, (other_residue, other_modulus, other_lower, other_upper) in enumerate(branches):
                if i != j and is_modular_square(other_residue - residue, gcd(modulus, other_modulus)):
                    assert other_upper <= lower
        for width in range(1, 361):
            output = []
            expected_size = 0
            for residue, modulus, lower, upper in branches:
                kernel = squarefree_kernel(modulus)
                square_period = kernel * modulus
                need = ((upper - lower) * width) // square_period
                for lift in range(kernel):
                    low = (residue + lift * modulus) % square_period
                    positions = [
                        x
                        for x in range(low, width, square_period)
                        if lower * width <= x < upper * width
                    ]
                    assert len(positions) >= need
                    output.extend(positions[x] for x in seeds[need])
                    expected_size += len(seeds[need])
            assert len(output) == len(set(output)) == expected_size
            assert all(not is_square(abs(x - y)) for x, y in combinations(output, 2))
            comparisons += 1
    return comparisons


def hulls_compatible(left, right, modulus):
    residue, lower, upper = left
    other_residue, other_lower, other_upper = right
    return (
        not (other_upper > lower and is_modular_square(other_residue - residue, modulus))
        and not (upper > other_lower and is_modular_square(residue - other_residue, modulus))
    )


def best_span(rows, modulus):
    result = 0
    for count in range(1, len(rows) + 1):
        for selected in combinations(rows, count):
            if all(hulls_compatible(x, y, modulus) for x, y in combinations(selected, 2)):
                result = max(result, sum(upper - lower for _, lower, upper in selected))
    return result


def grouped(points, modulus):
    groups = defaultdict(list)
    for x in points:
        groups[x % modulus].append(x)
    return groups


def check_quantile_cuts(sizes, cliques):
    inversion_checks = 0
    positive_conflicts = 0
    record_checks = 0
    for width in range(10, 65):
        for mask in islice(cliques((1 << width) - 1, sizes[width]), 6):
            points = [x for x in range(width) if mask & (1 << x)]
            for modulus in range(2, 13):
                kernel = squarefree_kernel(modulus)
                square_period = modulus * kernel
                groups = grouped(points, modulus)
                for proportion in (Fraction(1, 5), Fraction(1, 3)):
                    sections = []
                    for residue, row in groups.items():
                        cut = int(proportion * len(row))
                        lower, upper = row[cut], row[len(row) - cut - 1]
                        sections.append(((residue, lower, upper), row, cut))
                        if all(sizes[width]**2 * n >= sizes[n]**2 * width for n in range(1, width)):
                            mass = max(0, len(row) - 2 * cut - kernel)
                            assert sizes[width]**2 * kernel**2 * (upper - lower) >= mass**2 * width * square_period
                            record_checks += 1
                    for (left, xs, k), (right, ys, ell) in combinations(sections, 2):
                        if not hulls_compatible(left, right, modulus):
                            failures = sum(is_modular_square(abs(x - y), modulus) for x in xs for y in ys)
                            assert failures >= (k + 1) * (ell + 1)
                            positive_conflicts += 1
                        inversion_checks += 1
    return inversion_checks, positive_conflicts, record_checks


def check_true_example(sizes):
    points = [0, 2, 5, 7, 10, 28, 34, 40, 42, 45, 47, 52, 55, 57, 60, 62]
    assert sizes[63] == len(points) == 16
    assert all(not is_square(y - x) for x, y in combinations(points, 2))
    groups = grouped(points, 7)
    assert groups[0] == [0, 7, 28, 42]
    assert groups[6] == [34, 55, 62]
    rows = [(residue, row[0], row[-1]) for residue, row in groups.items() if len(row) >= 2]
    assert best_span(rows, 7) == 42
    trimmed_rows = [(0, 7, 28) if row[0] == 0 else row for row in rows]
    assert best_span(trimmed_rows, 7) == 49


if __name__ == "__main__":
    capacities, seeds, cliques = finite_capacity(64)
    packing = check_packing(seeds)
    inversion, conflicts, records = check_quantile_cuts(capacities, cliques)
    check_true_example(capacities)
    print(f"{packing} exact packings across four ordered variable-period examples")
    print(f"{inversion} actual hull pairs, including {conflicts} modular conflicts and {records} left-record bounds")
    print("Exact D(63)=16: trimming a single mod-7 hull improves span 42 -> 49")
