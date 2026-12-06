"""Verify the two complete windows, repair duals, and critical-span residue certificate."""

from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import isqrt, prod

from check_local_exchange_packing import bits, independent_masks, square
from check_sparse_phase_matching_certificates import certified_matching


N = 26
SHIFT = 51

EXPECTED_COST = [
    [7, 2, 0, 5, 10, 7, 3],
    [9, 7, 2, 0, 5, 10, 7],
    [4, 9, 7, 2, 0, 5, 10],
    [0, 5, 9, 7, 2, 0, 5],
    [2, 0, 4, 9, 7, 2, 0],
    [6, 1, 0, 5, 9, 7, 2],
    [8, 6, 2, 0, 4, 9, 7],
]


def primal_cost(states, cost):
    u = (-2, 0, -3, -7, -5, -3, 0)
    v = (7, 4, 2, 0, 3, 7, 5)
    assert all(u[i] + v[j] <= cost[i][j] for i in range(7) for j in range(7))
    pairing = (1, 2, 4, 0, 5, 6, 3)
    assert sum(cost[i][j] for i, j in enumerate(pairing)) == sum(u) + sum(v) == 8

    left_weights = (-1, -3, 1, -2, -4, 0)
    right_weights = tuple(Fraction(x, 2) for x in (7, -1, 3, 7, 1, -2))
    assert sum(w for w in left_weights + right_weights if w > 0) == 10
    for i, a in enumerate(states):
        assert sum(w for x, w in zip(range(20, 26), left_weights) if x in a) == (
            u[i] - (i == 0))
        assert sum(w for x, w in zip(range(20, 26), right_weights) if x in a) == (
            v[i] - (i == 0))

    left_choices = (1, 1, 2, 3, 4, 5, 5)
    right_choices = (2, 3, 4, 5, 5, 1, 1)
    expected = Counter(x for a in states for x in a)
    for choices in (left_choices, right_choices):
        assert Counter(x for i in choices for x in states[i]) == expected
    assert sum(cost[i][j] for i, j in zip(left_choices, right_choices)) == 6
    return expected


def find_witness_prime(d):
    for p in range(5, 1000, 4):
        if any(p % a == 0 for a in range(2, isqrt(p) + 1)):
            continue
        if pow(d, (p-1)//2, p) == p-1:
            return p
    raise AssertionError(f"no witness for {d}")


def residue_certificate(states):
    pattern = sorted(states[0] | {SHIFT+y for y in states[2]})
    differences = {d for d in range(1, SHIFT + N) if not square(d)}
    assert all(y-x in differences for x, y in combinations(pattern, 2))
    witnesses = {d: find_witness_prime(d) for d in differences}
    q = 10 * prod(set(witnesses.values()))
    assert len(pattern) == 20 and q*q >= 77
    assert all(q % p == 0 and p % 4 == 1 and
               pow(d, (p-1)//2, p) == p-1 and
               pow(-d, (p-1)//2, p) == p-1
               for d, p in witnesses.items())
    # Check a sample of actual finite translates without arithmetic relaxation.
    locations = (0, 2, 5, 7, 10, 12)
    replicated = sorted(q*q*e+x for e in locations for x in pattern)
    assert len(replicated) == 20*len(locations)
    assert all(not square(y-x) for x, y in combinations(replicated, 2))
    return q, len(differences)


def high_activity_marginal(masks, expected):
    z = 10_000
    partition = 0
    occupancy = Counter()
    for mask in masks:
        weight = z**mask.bit_count()
        partition += weight
        for x in bits(mask):
            occupancy[x] += weight
    error = sum(abs(Fraction(occupancy[x], partition)-Fraction(expected[x], 7))
                for x in range(N))
    assert error < Fraction(1278, 1_000_000)
    return error


def main():
    masks = independent_masks(N)
    assert max(mask.bit_count() for mask in masks) == 10
    states = [set(bits(mask)) for mask in sorted(masks, reverse=True)
              if mask.bit_count() == 10]
    assert len(states) == 7
    cost = []
    for a in states:
        row = []
        for b in states:
            edges = {(x, y) for x in a for y in b if square(SHIFT+y-x)}
            row.append(len(certified_matching(a, b, edges)))
        cost.append(row)
    assert cost == EXPECTED_COST
    expected = primal_cost(states, cost)
    q, differences = residue_certificate(states)
    error = high_activity_marginal(masks, expected)
    print(f"{len(masks)} genuine local configurations, seven maxima and 49 repair costs verified.")
    print(f"Both primal/dual values 8/7 and 6/7 verified; z=10000 marginal L1 error {float(error):.8f}.")
    print(f"Q={q} protects {differences} nonsquare gaps; 120 independent positions verified.")


if __name__ == "__main__":
    main()
