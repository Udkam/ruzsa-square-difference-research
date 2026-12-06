"""Exhaustive checks of the translated-shape condition in small square-free products."""

from collections import Counter
from itertools import combinations
from math import isqrt


def shape_counts(points, size):
    return Counter(tuple(x - values[0] for x in values)
                   for values in combinations(sorted(points), size))


def square_free(points):
    return all(isqrt(y - x) ** 2 != y - x for x, y in combinations(sorted(points), 2))


def verify_subsets(residues, alphabet, modulus, sizes):
    sites = [(r, a, modulus * r + modulus**2 * a) for r in residues for a in alphabet]
    assert square_free([z for _, _, z in sites])
    for mask in range(1 << len(sites)):
        selected = [site for i, site in enumerate(sites) if mask & (1 << i)]
        for t in sizes:
            total = Counter()
            for r in residues:
                total.update(shape_counts([a for s, a, _ in selected if s == r], t))
            physical = shape_counts([z for _, _, z in selected], t)
            assert (max(total.values(), default=0) < t) == (max(physical.values(), default=0) < t)
    return 1 << len(sites)


def verify_packing():
    n, t = 6, 3
    rows = []
    for mask in range(1 << n):
        row = tuple(i for i in range(n) if mask & (1 << i))
        if square_free(row):
            rows.append((len(row), shape_counts(row, t)))
    shapes = sorted({s for _, counts in rows for s in counts})
    assert len(shapes) == 2
    states = {(0,) * len(shapes): 0}
    capacities = []
    for k in range(1, 8):
        new = {}
        for state, value in states.items():
            for row_size, counts in rows:
                updated = tuple(used + counts[s] for used, s in zip(state, shapes))
                if max(updated) < t:
                    new[updated] = max(new.get(updated, 0), value + row_size)
        states = new
        capacities.append(max(states.values()))
        if k >= (t - 1) * len(shapes):
            assert capacities[-1] == (t - 1) * (k + len(shapes))
    return capacities


def verify_outer_failure():
    for t in range(3, 9):
        j, d = 19, 23
        rows = [[d * x for x in range(length)] for length in (2 * t - 3, t - 1, 1)]
        host = {j * r + j**2 * a for r, row in enumerate(rows) for a in row}
        cell = {j**2 * d * i for i in range(t - 1)} | {j}
        assert len(cell) == t and {a + b for a in cell for b in cell} <= host
        assert square_free(host)
        total = Counter()
        for row in rows:
            total.update(shape_counts(row, t))
        assert max(total.values()) <= t - 2


if __name__ == "__main__":
    residues = (0, 1, 3)
    checked = verify_subsets(residues, (0, 2, 5), 7, (2, 3))
    checked += verify_subsets(residues, (0, 5, 10, 15), 7, (2, 3))
    print(f"All {checked} physical subsets agree with the row criterion for t=2 and t=3.")
    print("P_3(6,k) for k=1,...,7:", verify_packing())
    verify_outer_failure()
    print("Weakened outer hypothesis fails for each t=3,...,8 on a true square-free set.")
