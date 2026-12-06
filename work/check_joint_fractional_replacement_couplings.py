"""Check exact two-cut coupling and actual square replacements on true capacities."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from math import isqrt
from random import Random

from check_first_square_capacity_increment import clique_search
from check_record_middle_digit_roots import capacities_from_ends, points, square_edges


def collision(x, y):
    gap = abs(x-y)
    return isqrt(gap)**2 == gap


def old_neighbors(old, new):
    return {x for x in old if any(collision(x, y) for y in new)}


def threshold_bins(side, fractions):
    cuts = sorted({Fraction(0), Fraction(1), *(fractions[x] for x in side)})
    return list(zip(cuts, cuts[1:]))


def greedy_coupling(left, right, fractions):
    assert all(fractions[x] + fractions[y] <= 1 for x in left for y in right if collision(x, y))
    vbins = threshold_bins(right, fractions)
    remaining = [v1-v0 for v0, v1 in vbins]
    plan = []
    for u0, u1 in threshold_bins(left, fractions):
        demand = u1-u0
        cutoff = max((fractions[y] for x in left for y in right
                      if u0 < fractions[x] and collision(x, y)), default=Fraction(0))
        for j, (v0, _) in enumerate(vbins):
            if v0 < cutoff or not remaining[j]:
                continue
            delivered = min(demand, remaining[j])
            plan.append((u0, v0, delivered))
            demand -= delivered
            remaining[j] -= delivered
            if not demand:
                break
        assert not demand
    assert not any(remaining)
    return plan


def old_load(old_point, left, right, fractions, plan):
    left_cut = max((fractions[x] for x in left if collision(old_point, x)), default=0)
    right_cut = max((fractions[x] for x in right if collision(old_point, x)), default=0)
    if plan is None:
        return min(1, left_cut + right_cut)
    return sum(weight for u, v, weight in plan if u < left_cut or v < right_cut)


def check_coupling_exhaustively():
    rng = Random(404066)
    sixths = [Fraction(j, 6) for j in range(6)]
    accepted = 0
    for _ in range(180):
        left = rng.sample(range(28), 3)
        right = rng.sample(sorted(set(range(28))-set(left)), 3)
        if any(collision(x, y) for side in (left, right) for x, y in combinations(side, 2)):
            continue
        fractions = {x: Fraction(rng.randrange(1, 6), 6) for x in left + right}
        cross = [(x, y) for x in left for y in right if collision(x, y)]
        if not cross or any(fractions[x] + fractions[y] > 1 for x, y in cross):
            continue
        accepted += 1
        plan = greedy_coupling(left, right, fractions)
        rectangles = list(product(sixths, repeat=2))
        limits = {p: sum(mass for u, v, mass in plan if u < p[0] and v < p[1]) for p in rectangles}
        for permutation in permutations(sixths):
            if any(u < fractions[x] and v < fractions[y] for u, v in zip(sixths, permutation)
                   for x, y in cross):
                continue
            for a, b in rectangles:
                count = sum(u < a and v < b for u, v in zip(sixths, permutation))
                assert Fraction(count, 6) <= limits[a, b]
    assert accepted >= 10
    return accepted


def check_unit_mask(capacities, cliques):
    n = 40
    assert capacities[n] == 12
    unit_mask = tuple(x for x in range(n) if capacities[x+1] > capacities[x])
    left, right = (0, 2, 5, 7, 19, 24), (26, 29, 31, 34, 39)
    assert all(0 <= x < 28 for x in left) and all(23 <= x < 40 for x in right)
    assert left[-1] in range(23, 28) and right[0] in range(23, 28)
    squares64 = {x*x % 64 for x in range(64)}
    assert all((y-x) % 64 not in squares64 for x in left for y in right)
    assert not square_edges(left+right)
    hit_left = old_neighbors(unit_mask, left)
    hit_right = old_neighbors(unit_mask, right)
    assert (len(hit_left), len(hit_right), len(hit_left | hit_right)) == (7, 6, 10)
    assert hit_left & hit_right == {10, 15, 20}
    fractions = {x: Fraction(1, 2) for x in left+right}
    plan = greedy_coupling(left, right, fractions)
    assert sum(fractions.values()) == Fraction(11, 2)
    assert sum(old_load(x, left, right, fractions, None) for x in unit_mask) == Fraction(13, 2)
    assert sum(old_load(x, left, right, fractions, plan) for x in unit_mask) == 5
    genuine = [points(mask) for mask in cliques((1 << n)-1, capacities[n])]
    assert Counter(len(old_neighbors(a, left+right)) for a in genuine) == {11: 59, 12: 7}


def check_true_fractional_example(capacities):
    old = (0, 2, 5, 8, 13, 26, 31, 43, 45, 48, 50, 53, 55, 58, 60, 63, 65)
    assert len(old) == capacities[66] and not square_edges(old)
    assert all(capacities[66]**3*u > capacities[u]**3*66 for u in range(1, 66))
    assert old_neighbors(old, (28,)) == old_neighbors(old, (37,)) == {53}
    assert collision(28, 37)
    fractional = {28: Fraction(1, 2), 37: Fraction(1, 2)}
    gap_plan = greedy_coupling((28,), (37,), fractional)
    assert old_load(53, (28,), (37,), fractional, gap_plan) == 1

    left, right = (25, 28), (37, 49)
    assert not square_edges(left) and not square_edges(right)
    assert [(x, y) for x in left for y in right if collision(x, y)] == [(28, 37)]
    fractions = {25: Fraction(3, 4), 28: Fraction(1, 4), 37: Fraction(1, 4), 49: Fraction(1, 2)}
    plan = greedy_coupling(left, right, fractions)
    assert old_load(53, left, right, fractions, None) == Fraction(3, 4)
    assert old_load(53, left, right, fractions, plan) == Fraction(1, 2)


if __name__ == "__main__":
    adjacency, cliques, extendable = clique_search(66)
    capacities = capacities_from_ends(66, adjacency, extendable)
    certified = check_coupling_exhaustively()
    check_unit_mask(capacities, cliques)
    check_true_fractional_example(capacities)
    print(f"Greedy joint CDF dominates all legal six-atom permutations on {certified} actual-square cases.")
    print("I40 modular-64 guarded replacements: unit mask charged 10; all 66 true extrema pay at least 11.")
    print("I66 strict record: naive fractional gain 1/2; exact coupling reduces genuine old-point charge 3/4 to 1/2.")
