"""Enumerate real square edges and exact hard-core weights for cube interfaces."""

from fractions import Fraction
from itertools import combinations, product
from math import isqrt, prod


def issquare(n):
    return n > 0 and isqrt(n) ** 2 == n


def next_prime(n):
    return next(p for p in range(n + 1, 2 * n) if all(p % j for j in range(2, isqrt(p) + 1)))


def template(d):
    m = 2**d
    p = next_prime(m)
    t = 100 * p * m + 1
    numerators = [p * 2**i for i in range(d)]
    denominators = [t*t + a*a for a in numerators]
    root = prod(denominators)
    weights = []
    for a, denom in zip(numerators, denominators):
        low_root = (root // denom) * (t*t - a*a - 2*a*t)
        high_root = (root // denom) * (t*t - a*a + 2*a*t)
        w = high_root**2 - root**2
        assert w > 0 and root**2 - low_root**2 == w
        weights.append(w)
    x = [sum(w for i, w in enumerate(weights) if mask >> i & 1) for mask in range(m)]
    assert len({v % (p*p) for v in x}) == m and max(x) * 10 < root**2
    residues = {v*v % p for v in range(p)}
    q = next(n for n in range(2*root, 2*root+p) if (n*n-root*root) % p not in residues)
    return x, [root*root+v for v in x], [q*q+v for v in x]


def neighborhood_masks(x, y):
    return [sum(1 << i for i, b in enumerate(y) if issquare(abs(a-b))) for a in x]


def audit(d):
    x, y, v = template(d)
    m = len(x)
    for bank in (x, y, v):
        assert all(not issquare(abs(a-b)) for a, b in combinations(bank, 2))
    assert all(not issquare(abs(a-b)) for a, b in product(y, v))
    old_neighbors = neighborhood_masks(x, y)
    new_neighbors = neighborhood_masks(x, v)
    for i in range(m):
        assert new_neighbors[i] >> i & 1
        assert all(old_neighbors[i] >> j & 1 for j in [i] + [i ^ (1 << t) for t in range(d)])
    maximal_old = []
    full_capacity = 0
    totals = {z: [0, 0] for z in (Fraction(1, 2), Fraction(1), Fraction(2))}
    old_masks, new_masks = [0] * (1 << m), [0] * (1 << m)
    for mask in range(1 << m):
        if mask:
            bit = mask & -mask
            index = bit.bit_length() - 1
            old_masks[mask] = old_masks[mask ^ bit] | old_neighbors[index]
            new_masks[mask] = new_masks[mask ^ bit] | new_neighbors[index]
        occupied = mask.bit_count()
        old_free = m - old_masks[mask].bit_count()
        new_free = m - new_masks[mask].bit_count()
        old_cap = occupied + old_free
        assert old_cap <= m
        if old_cap == m:
            maximal_old.append(mask)
        full_capacity = max(full_capacity, old_cap + new_free)
        for z, sums in totals.items():
            a, b = z.numerator, z.denominator
            # Partition sums multiplied by b^(2m) and b^(3m), respectively.
            old_term = a**occupied * b**(m-occupied) * (a+b)**old_free * b**(m-old_free)
            sums[0] += old_term
            sums[1] += old_term * (a+b)**new_free * b**(m-new_free)
    assert maximal_old == [0, (1 << m)-1]
    assert full_capacity == 2*m
    for z, (old_sum, joint_sum) in totals.items():
        a, b = z.numerator, z.denominator
        old_relative = Fraction(old_sum, b**m * (a+b)**m)
        deficit_ratio = Fraction(old_sum * (a+b)**m, joint_sum)
        assert 1 <= deficit_ratio <= old_relative
        assert old_relative ** (d+1) <= 2**m
    copies = [[5*j + 25*w for w in x+y+v] for j in range(3)]
    assert all(not issquare(abs(a-b)) for first, second in combinations(copies, 2)
               for a, b in product(first, second))
    print(f"d={d}, {m} vertices per bank, old maxima=2, capacities {m}+{m}={full_capacity}; "
          f"exact partition inequalities at z=1/2,1,2 and three disjoint copies verified")


def audit_cycle(u):
    delta = 4*u*(u+1)
    r = u*u+u-1
    x = [delta*i for i in range(u)]
    y = [r*r + a for a in x]
    residues = {a*a % u for a in range(u)}
    q = next(t for t in range(2*r, 2*r+u) if (t*t-r*r) % u not in residues)
    v = [q*q + a for a in x]
    assert max(x) < min(y) and max(y) < min(v)
    assert all(not issquare(abs(a-b)) for bank in (x, y, v) for a, b in combinations(bank, 2))
    assert all(not issquare(abs(a-b)) for a, b in product(y, v))
    n_old = neighborhood_masks(x, y)
    n_new = neighborhood_masks(x, v)
    for i in range(u):
        assert n_old[i] >> i & 1 and n_old[i] >> ((i+1) % u) & 1
        assert n_new[i] >> i & 1
    maximum_masks = []
    mask_union = [0] * (1 << u)
    for mask in range(1 << u):
        if mask:
            bit = mask & -mask
            mask_union[mask] = mask_union[mask ^ bit] | n_old[bit.bit_length() - 1]
        size = mask.bit_count() + u - mask_union[mask].bit_count()
        assert size <= u
        if size == u:
            maximum_masks.append(mask)
    assert maximum_masks == [0, (1 << u) - 1]
    print(f"cycle u={u}, r={r}, q={q}: physical cyclic matching, shielding and two maxima verified")


if __name__ == "__main__":
    for dimension in (2, 3, 4):
        audit(dimension)
    for cycle_prime in (3, 5, 7, 11, 13):
        audit_cycle(cycle_prime)
