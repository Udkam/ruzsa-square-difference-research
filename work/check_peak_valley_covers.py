"""Integer checks for record bounds and exact rational optima for a small peak."""
from fractions import Fraction as F
from functools import cache
from math import isqrt


def square(n):
    return isqrt(n) ** 2 == n


@cache
def capacity(step, width):
    neighbors = [
        sum(1 << j for j in range(width) if j != i and square(step * abs(j - i)))
        for i in range(width)
    ]

    @cache
    def solve(mask):
        if not mask:
            return 0
        first = mask & -mask
        rest = mask ^ first
        return max(solve(rest), 1 + solve(rest & ~neighbors[first.bit_length() - 1]))

    return solve((1 << width) - 1)


def D(width):
    return capacity(1, width)


def lengths(step, width):
    d = next(step // q**2 for q in range(isqrt(step), 0, -1) if step % q**2 == 0)
    return [(width - 1 - r) // d + 1 for r in range(min(d, width))]


def ceildiv(a, b):
    return (a + b - 1) // b


def check_record_bounds():
    checked = 0
    for x in range(2, 23):
        # Fourth powers of the upper and lower record defects at s=3/4,t=1/2.
        hi = max(F(D(j)**4 * x**3, D(x)**4 * j**3) for j in range(1, x + 1))
        for u in range(1, 23):
            lo = max(F(D(u)**4 * j**2, u**2 * D(j)**4) for j in range(1, u + 1))
            for w in range(1, x + 1):
                for m in range(1, 12):
                    rows = lengths(m, w)
                    c = capacity(m, w)
                    assert c == sum(map(D, rows))
                    cost = sum(D(ceildiv(u * r, x)) for r in rows)
                    assert F(c, D(x))**4 <= hi * lo * F(max(rows), x) * F(cost, D(u))**4
                    if u*w >= 2*x*len(rows):
                        scaled = capacity(m, u*w // x)
                        assert F(c, D(x))**4 <= 16 * hi * lo * F(w, x*len(rows)) * F(scaled, D(u))**4
                    checked += 1
    return checked


def fractional_cover(points, constraints):
    # Solve the packing dual; the initial slack basis is feasible.
    count = len(points)
    masks = list(constraints)
    rows = [[F(bool(mask & (1 << i))) for i in range(count)] for mask in masks]
    bounds = [F(constraints[mask]) for mask in masks]
    reduced, value = [F(1)] * count, F(0)
    basic = list(range(count, count + len(rows)))
    nonbasic = list(range(count))
    while any(g > 0 for g in reduced):
        j = min((j for j, g in enumerate(reduced) if g > 0), key=nonbasic.__getitem__)
        i = min((i for i, row in enumerate(rows) if row[j] > 0),
                key=lambda i: (bounds[i] / rows[i][j], basic[i]))
        pivot = rows[i][j]
        newrow = [v / pivot for v in rows[i]]
        newrow[j] = 1 / pivot
        newbound = bounds[i] / pivot
        for k, row in enumerate(rows):
            if k != i and row[j]:
                coeff = row[j]
                bounds[k] -= coeff * newbound
                row[j] = F(0)
                rows[k] = [a - coeff*b for a, b in zip(row, newrow)]
        gain = reduced[j]
        value += gain * newbound
        reduced[j] = F(0)
        reduced = [a - gain*b for a, b in zip(reduced, newrow)]
        basic[i], nonbasic[j] = nonbasic[j], basic[i]
        rows[i], bounds[i] = newrow, newbound

    dual = {i: val for i, val in zip(basic, bounds) if i < count}
    cover = {masks[v-count]: -g for v, g in zip(nonbasic, reduced) if v >= count}
    assert all(v >= 0 for v in [*dual.values(), *cover.values()])
    assert sum(dual.values()) == value == sum(constraints[m] * v for m, v in cover.items())
    assert all(sum(v for i, v in dual.items() if m >> i & 1) <= c for m, c in constraints.items())
    assert all(sum(v for m, v in cover.items() if m >> i & 1) >= 1 for i in range(count))
    return value, dual, {mask: v for mask, v in cover.items() if v}


def example():
    x = 28
    points = (0, 2, 5, 7, 10, 12, 15, 17, 20, 22)
    assert len(points) == D(x) and all(not square(b-a) for a in points for b in points if b>a)
    for u in (4, 7, 12, 20, 40):
        # Require every internal square-step fibre to have at most X/sqrt(U) positions.
        for square_only in (True, False):
            costs = {}
            representatives = {}
            for m in range(1, x):
                if square_only and not square(m):
                    continue
                for w in range(1, 2 + (x-1)//m):
                    rows = lengths(m, w)
                    if u * max(rows)**2 > x*x:
                        continue
                    price = sum(D(ceildiv(u*r, x)) for r in rows)
                    for a in range(x-m*(w-1)):
                        mask = sum(1 << i for i, v in enumerate(points)
                                   if a <= v <= a+m*(w-1) and (v-a) % m == 0)
                        if mask and (mask not in costs or price < costs[mask]):
                            costs[mask] = price
                            representatives[mask] = (a, m, w)
            optimum, dual, cover = fractional_cover(points, costs)
            print(f'U={u}, square steps only={square_only}, cost={optimum}, D(U)={D(u)}')
            if u == 7 and square_only:
                print('Dual weights on the ten points:', [str(dual.get(i, 0)) for i in range(len(points))])
                print('Primal (start, step, width, weight):',
                      [(*representatives[mask], str(v)) for mask, v in sorted(cover.items())])


if __name__ == '__main__':
    print('Exact window/record checks:', check_record_bounds())
    example()
