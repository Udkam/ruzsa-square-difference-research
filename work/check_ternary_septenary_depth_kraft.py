"""Verify Paley-7 shape bounds and private-depth Kraft budgets on actual schedules."""

from fractions import Fraction
from functools import cache
from itertools import combinations, product
from math import log
from random import Random

from check_one_asymmetric_axis import assert_schedule, square_step


def arc7(x, y):
    return (y - x) % 7 in (1, 2, 4)


@cache
def ternary_shape(vertices):
    if len(vertices) <= 1:
        return True
    for arity in (2, 3):
        for coloring in product(range(arity), repeat=len(vertices)):
            if len(set(coloring)) != arity:
                continue
            fibers = [tuple(x for x, c in zip(vertices, coloring) if c == j) for j in range(arity)]
            arrows = ((0, 1),) if arity == 2 else ((0, 1), (1, 2), (2, 0))
            if all(arc7(x, y) for i, j in arrows for x in fibers[i] for y in fibers[j]):
                if all(ternary_shape(group) for group in fibers):
                    return True
    return False


def check_tournaments():
    assert all(arc7(x, y) for x, y in combinations((0, 1, 2), 2))
    assert all(arc7(x, y) for x, y in ((1, 2), (2, 4), (4, 1)))
    assert ternary_shape((0, 1, 2, 3))
    assert not any(ternary_shape(vertices) for vertices in combinations(range(7), 5))
    assert all(sum(arc7(x, y) for y in range(7)) == 3 for x in range(7))


def earliest_layers(cells):
    remaining = set(range(len(cells)))
    layers = []
    while remaining:
        earliest = {i for i in remaining if all(i == j or not square_step(cells[i], cells[j])
                                                for j in remaining)}
        if not earliest:
            return None
        layers.append(earliest)
        remaining -= earliest
    return layers


def odd_projection(residue, prime, depth):
    return sum((residue // prime**(2*j + 1)) % prime * prime**j for j in range(depth // 2))


def check_layout(cells):
    layers = earliest_layers(cells)
    assert layers is not None
    times = {i: j for j, layer in enumerate(layers) for i in layer}
    n = len(layers)
    assert_schedule([(cell, Fraction(times[i], n), Fraction(times[i]+1, n))
                     for i, cell in enumerate(cells)])
    odd3 = max(cell[3][0] // 2 for cell in cells)
    odd7 = max(cell[7][0] // 2 for cell in cells)
    counts = [0] * len(cells)
    for fixed3, fixed7 in product(range(3**odd3), range(7**odd7)):
        all_rows = Fraction(0)
        cover3, cover7 = [Fraction(0)] * n, [Fraction(0)] * n
        for i, cell in enumerate(cells):
            e, x = cell[3]
            f, y = cell[7]
            if fixed3 % 3**(e // 2) != odd_projection(x, 3, e):
                continue
            if fixed7 % 7**(f // 2) != odd_projection(y, 7, f):
                continue
            counts[i] += 1
            a, b = (e + 1) // 2, (f + 1) // 2
            all_rows += Fraction(1, 3**(a + b))
            cover3[times[i]] += Fraction(1, 3**a)
            cover7[times[i]] += Fraction(1, 4**b)
        assert all_rows <= 1 and max(cover3) <= 1 and max(cover7) <= 1
    for i, cell in enumerate(cells):
        assert counts[i] == 3**(odd3 - cell[3][0] // 2) * 7**(odd7 - cell[7][0] // 2)
    return 3**odd3 * 7**odd7


def check_private_depths():
    tight_overlap = [
        {3: (1, 0), 7: (1, 0)},
        {3: (3, 2), 7: (1, 1)},
        {3: (3, 20), 7: (1, 2)},
        {3: (1, 1), 7: (1, 3)},
    ]
    assert earliest_layers(tight_overlap) == [set(range(4))]
    assert sum(Fraction(1, 4**((cell[7][0]+1) // 2)) for cell in tight_overlap) == 1
    cuts = check_layout(tight_overlap)

    rng = Random(370749)
    largest_overlap = 0
    for _ in range(40):
        cells = []
        for _ in range(50):
            e, f = rng.randrange(6), rng.randrange(5)
            if not e and not f:
                continue
            cell = {3: (e, rng.randrange(3**e)), 7: (f, rng.randrange(7**f))}
            if earliest_layers(cells + [cell]) is not None:
                cells.append(cell)
            if len(cells) == 18:
                break
        largest_overlap = max(largest_overlap, max(map(len, earliest_layers(cells))))
        cuts += check_layout(cells)
    assert largest_overlap >= 2
    return cuts


if __name__ == "__main__":
    check_tournaments()
    cuts = check_private_depths()
    print(f"Paley7: T=3, ternary-shape max=4; verified 41 schedules and {cuts} odd-digit cuts")
    print(f"3*4^2=48<49; exponent upper {(log(48)+log(7))/(log(48)+2*log(7)):.12f}")
