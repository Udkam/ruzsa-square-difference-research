"""Exact checks for the six-point marginal example on the square graph of I_(401²)."""

from fractions import Fraction
from math import comb, isqrt


Q = 401
P = Fraction(1, 4 * Q**2)


def residue_patterns(size):
    """One equality pattern for each partition of the queried positions."""
    if size == 0:
        yield ()
        return
    for prefix in residue_patterns(size - 1):
        for label in range(max(prefix, default=-1) + 2):
            yield (*prefix, label)


def moment(labels, mask):
    selected = [label for i, label in enumerate(labels) if mask & (1 << i)]
    degree = len(selected)
    if degree > 3 or len(set(selected)) > 1:
        return Fraction(0)
    return P**degree * Q ** comb(degree, 2)


def verify_atoms(labels):
    moments = [moment(labels, mask) for mask in range(1 << len(labels))]
    atoms = moments.copy()
    for i in range(len(labels)):
        bit = 1 << i
        for mask in range(len(atoms)):
            if not mask & bit:
                atoms[mask] -= atoms[mask | bit]
    assert min(atoms) >= 0 and sum(atoms) == 1
    for mask, weight in enumerate(atoms):
        occupied = {label for i, label in enumerate(labels) if mask & (1 << i)}
        assert not weight or len(occupied) <= 1
    # Recover every inclusion probability, so overlapping queries agree.
    for mask, expected in enumerate(moments):
        assert sum(w for s, w in enumerate(atoms) if s & mask == mask) == expected


def main():
    assert all(Q % d for d in range(2, isqrt(Q) + 1))
    assert all((r * r) % Q for r in range(1, Q))
    count = 0
    for size in range(7):
        for labels in residue_patterns(size):
            verify_atoms(labels)
            count += 1
    # The other covariance summand is a diagonal congruence of Q*H-J,
    # which is positive semidefinite by Cauchy applied to the Q class sums.
    for weight in (P, Q * P, Fraction(0)):
        assert weight - Q * weight**2 >= 0
    # Unnormalized second moments for a query that fixes one site to zero.
    pair = moment((0, 0), 3)
    triple = moment((0, 0, 0), 7)
    for diagonal, off_diagonal in ((P - pair, pair - triple), (P, pair)):
        assert off_diagonal >= 0 and diagonal - off_diagonal >= P / 2
    assert (Q**2 - 1) * P**2 / (1 - P) < P / 4
    triple_mean = Q * comb(Q, 3) * moment((0, 0, 0), 7)
    # Products of two different triple indicators have degree 4, 5 or 6.
    assert all(moment((0,) * degree, (1 << degree) - 1) == 0 for degree in (4, 5, 6))
    variance = triple_mean * (1 - triple_mean)
    assert triple_mean > 1 and variance < 0
    print(f"N={Q**2}, residue patterns through six points={count}")
    print(f"triple-count mean={triple_mean}, formal variance={variance}")


if __name__ == "__main__":
    main()
