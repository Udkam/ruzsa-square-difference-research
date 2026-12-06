"""Certify greedy weighted square-fibre allocations against all random channels."""

from fractions import Fraction
from math import isqrt, prod

from check_adaptive_square_entropy import extremizers, solve


def upper_three_quarters(a, b, grid=10**6):
    """Rational upper bound for (a/b)^(3/4), exact at one."""
    numerator = grid**4 * a**3
    denominator = b**3
    root = isqrt(isqrt(numerator//denominator))
    if root**4 * denominator < numerator:
        root += 1
    return Fraction(root, grid)


def audit(n, points, low, high):
    m = len(points)
    cells = []
    for q in range(2, isqrt((n-1)//(low-1))+1):
        groups = {}
        for x in points:
            groups.setdefault(x % q**2, set()).add(x)
        for residue in sorted(groups):
            length = 1+(n-1-residue)//q**2
            if low <= length <= high:
                cells.append((q, residue, length, groups[residue]))

    remaining = set(points)
    blocks = []
    while remaining:
        q, r, length, cell = max(
            cells, key=lambda col: Fraction(len(remaining & col[3])**4, col[2]**3)
        )
        selected = remaining & cell
        assert selected, "No allowed square class contains one of the remaining points"
        blocks.append((q, r, length, selected))
        remaining -= selected

    # e^(4mG) for s=3/4. All sign decisions are rational comparisons.
    exp_cost = prod((Fraction(m, len(block))**4 * Fraction(length, n)**3)**len(block)
                    for _, _, length, block in blocks)
    charge_upper = max(
        sum(Fraction(len(cell & block), len(block))*upper_three_quarters(bwidth, length)
            for _, _, bwidth, block in blocks)
        for _, _, length, cell in cells
    )
    return exp_cost <= 1, exp_cost > charge_upper**(4*m), charge_upper, blocks


def main():
    for n, low, high, expected in [(34, 2, 10, (308, 40, 234, 38)),
                                  (56, 2, 15, (226, 128, 6, 112)),
                                  (73, 2, 15, (12, 10, 2, 5))]:
        points = sorted(extremizers(n))
        passed, excluded, extra = [], [], []
        for i, a in enumerate(points, 1):
            yes, no, cap, blocks = audit(n, a, low, high)
            assert not (yes and no)
            if no:
                excluded.append(i)
            if yes:
                passed.append(i)
                root, _, tree, *_ = solve(n, a, low, high)
                if tree < root:
                    extra.append(i)
            if n == 73 and i == 1:
                assert cap == 1
                assert [(q, len(b)) for q, _, _, b in blocks] == [(5, 2)]*8 + [(6, 1)]*4
        assert (len(points), len(passed), len(excluded), len(extra)) == expected
        print(f"I{n}: {len(points)} peaks, {len(passed)} feasible, "
              f"{len(excluded)} impossible, {len(extra)} feasible beyond any query tree")
        if n == 73:
            print("Full classification, impossible:", excluded, "extra positives:", extra)


if __name__ == "__main__":
    main()
