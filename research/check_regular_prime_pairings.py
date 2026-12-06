"""Check compatible bijections on every 5 by 5 subtable at scale 46.

A support is a set of cells whose integer products have no square differences.
Its permanent counts all bijections it contains. Its largest regular factor
counts how many pairwise cell-disjoint bijections it can contain simultaneously.
Run from the project root with python -B research/check_regular_prime_pairings.py.
"""

from collections import Counter
from itertools import combinations, permutations
from math import isqrt

from check_prime_product_graph import direct_edges, edges_from_rows, primes_three_mod_four


SIZE = 5
FULL = (1 << (SIZE * SIZE)) - 1
PERMUTATIONS = tuple(permutations(range(SIZE)))


def cell(row, column):
    return 1 << (SIZE * row + column)


MATCHINGS = tuple(sum(cell(i, j) for i, j in enumerate(p)) for p in PERMUTATIONS)
COLUMNS = tuple(sum(cell(i, j) for i in range(SIZE)) for j in range(SIZE))
ROW_SUBSETS = tuple(
    (len(rows), sum(cell(i, j) for i in rows for j in range(SIZE)))
    for count in range(1, SIZE + 1)
    for rows in combinations(range(SIZE), count)
)


def covering_supports(conflicts):
    """Every legal subset lies in at least one returned legal support."""
    candidates = {FULL}
    for left, right in conflicts:
        following = set()
        for support in candidates:
            if support & left and support & right:
                following.update((support ^ left, support ^ right))
            else:
                following.add(support)
        candidates = following
    return sorted(candidates)


def has_factor(support, degree):
    """Max-flow/min-cut with row and column capacities degree and unit cells.

    For fixed source-side rows X, minimizing the cut separately over the side
    of each column j costs min(degree, |N(j) intersect X|) at that column.
    """
    for size, rows in ROW_SUBSETS:
        available = support & rows
        capacity = sum(min(degree, (available & column).bit_count()) for column in COLUMNS)
        if capacity < degree * size:
            return False
    return True


def factor_witness(support, degree):
    chosen = []
    while degree:
        for permutation, matching in zip(PERMUTATIONS, MATCHINGS):
            if support & matching == matching and has_factor(support ^ matching, degree - 1):
                chosen.append(permutation)
                support ^= matching
                degree -= 1
                break
        else:
            raise AssertionError("a feasible regular bipartite factor must decompose")
    return chosen


def main():
    n = 46
    rows = primes_three_mod_four(10 * n, 11 * n)
    columns = primes_three_mod_four(13 * n, 14 * n)
    edges = direct_edges(rows, columns)
    assert edges == edges_from_rows(rows, columns, isqrt(24 * n * n - 1))
    assert len(rows) == 7 and len(columns) == SIZE
    print(f"Rows {rows}, columns {columns}, {len(edges)} square-conflict edges.")
    print("row primes | conflicts | leaf supports | largest factor | largest permanent")
    histogram = Counter()
    best_factor = best_permanent = None
    for selected in combinations(rows, SIZE):
        positions = {(p, q): cell(i, j) for i, p in enumerate(selected)
                     for j, q in enumerate(columns)}
        conflicts = [(positions[a], positions[b]) for a, b in sorted(edges)
                     if a in positions and b in positions]
        supports = covering_supports(conflicts)
        factor = 0
        factor_support = 0
        permanent = 0
        permanent_support = 0
        for support in supports:
            assert not any(support & a and support & b for a, b in conflicts)
            count = sum(support & matching == matching for matching in MATCHINGS)
            if count > permanent:
                permanent, permanent_support = count, support
            # A degree-r factor contains SIZE*r cells. Lower degrees that
            # cannot improve this subtable's current record need no search.
            for degree in range(support.bit_count() // SIZE, factor, -1):
                if has_factor(support, degree):
                    factor, factor_support = degree, support
                    break
        histogram[factor, permanent] += 1
        print(f"{selected} | {len(conflicts)} | {len(supports)} | {factor} | {permanent}")
        # Among tied records, exhibit a subtable with more actual conflicts.
        if best_factor is None or (factor, len(conflicts)) > best_factor[:2]:
            best_factor = (factor, len(conflicts), selected, factor_support)
        if best_permanent is None or (permanent, len(conflicts)) > best_permanent[:2]:
            best_permanent = (permanent, len(conflicts), selected, permanent_support)

    print("Counts by (largest factor, largest permanent):", dict(sorted(histogram.items())))
    degree, _, selected, support = best_factor
    witness = factor_witness(support, degree)
    products = [p * columns[j] for perm in witness for p, j in zip(selected, perm)]
    assert len(set(products)) == len(products) == SIZE * degree
    assert all(isqrt(abs(x - y)) ** 2 != abs(x - y) for x, y in combinations(products, 2))
    print(f"Maximum factor {degree}. For rows {selected}, its disjoint column permutations are")
    for perm in witness:
        print(" ", tuple(columns[j] for j in perm))
    count, _, selected, support = best_permanent
    omitted = [(p, q) for i, p in enumerate(selected) for j, q in enumerate(columns)
               if not support & cell(i, j)]
    print(f"Maximum permanent {count}. For rows {selected}, omit {omitted}.")


if __name__ == "__main__":
    main()
