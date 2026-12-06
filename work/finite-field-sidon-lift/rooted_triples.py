"""Exact rooted dimension check for every possible ordered 3 by 3 integer sum table.

Parameters are (translation, two successive row gaps, two successive column gaps).
An equality off a row and column requires one positive row gap to equal one
positive column gap. Each side has three possible gaps when the full gap is
included. Taking all subsets of these nine equations covers every realization.
"""

from fractions import Fraction
from itertools import combinations, product


def rank(rows):
    matrix = [list(map(Fraction, row)) for row in rows]
    pivots = 0
    for column in range(5):
        pivot = next(
            (i for i in range(pivots, len(matrix)) if matrix[i][column]),
            None,
        )
        if pivot is None:
            continue
        matrix[pivots], matrix[pivot] = matrix[pivot], matrix[pivots]
        leading = matrix[pivots]
        for i in range(pivots + 1, len(matrix)):
            if matrix[i][column]:
                ratio = matrix[i][column] / leading[column]
                matrix[i] = [a - ratio * b for a, b in zip(matrix[i], leading)]
        pivots += 1
    return pivots


def subtract(left, right):
    return tuple(a - b for a, b in zip(left, right))


def audit():
    entries = [
        (1, int(row > 0), int(row > 1), int(col > 0), int(col > 1))
        for row, col in product(range(3), repeat=2)
    ]
    comparisons = [
        subtract(entries[3 * row_lo + col_hi], entries[3 * row_hi + col_lo])
        for row_lo, row_hi in combinations(range(3), 2)
        for col_lo, col_hi in combinations(range(3), 2)
    ]
    assert len(comparisons) == 9
    closures = set()
    audited = cases = tight = 0
    for mask in range(1 << len(comparisons)):
        equations = [eq for j, eq in enumerate(comparisons) if (mask >> j) & 1]
        base_rank = rank(equations)
        # Entries have the same color exactly when the equations force equality.
        colors = tuple(
            next(
                j for j in range(i + 1)
                if rank(equations + [subtract(value, entries[j])]) == base_rank
            )
            for i, value in enumerate(entries)
        )
        if colors in closures:
            continue
        closures.add(colors)
        if any(
            colors[i] == colors[j]
            for i, j in combinations(range(9), 2)
            if i // 3 == j // 3 or i % 3 == j % 3
        ):
            continue
        audited += 1
        representatives = sorted(set(colors))
        for fixed_mask in range(1, 1 << len(representatives)):
            fixed = [
                entries[i] for j, i in enumerate(representatives)
                if (fixed_mask >> j) & 1
            ]
            free_dimension = 5 - rank(equations + fixed)
            unfixed = len(representatives) - len(fixed)
            assert 2 * free_dimension <= unfixed, (colors, fixed_mask)
            if len(fixed) >= 2 and unfixed:
                assert 2 * free_dimension < unfixed, (colors, fixed_mask)
            tight += int(unfixed > 0 and 2 * free_dimension == unfixed)
            cases += 1
    print(f"512 equation subsets; {len(closures)} closures; {audited} audited patterns")
    print(f"{cases} nonempty rooted color subsets; {tight} nontrivial equalities")


if __name__ == "__main__":
    audit()

