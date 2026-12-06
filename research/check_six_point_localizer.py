"""Exact PSD and local-capacity checks on the six Boolean generators."""

from fractions import Fraction
from itertools import combinations
from math import comb, isqrt, prod


P = Fraction(1, 16)
VAR = P * (1 - P)
ALL = 63


def bits(mask):
    return tuple(i for i in range(6) if mask & (1 << i))


def atom_mass(state):
    # The signed perturbation changes only the inclusion moment of all six bits.
    k = state.bit_count()
    return P**k * (1 - P)**(6 - k) - (-1)**(6 - k) * VAR**3


def main():
    atoms = [atom_mass(state) for state in range(64)]
    for subset in range(64):
        inclusion = sum(mass for state, mass in enumerate(atoms) if state & subset == subset)
        assert inclusion == P**subset.bit_count() - (VAR**3 if subset == ALL else 0)

    # Integer-scaled, centred monomials form a basis through degree three.
    rows = [s for s in range(64) if s.bit_count() <= 3]
    values = {s: [prod(16*((state >> i) & 1)-1 for i in bits(s)) for state in range(64)]
              for s in rows}
    for s in rows:
        for t in rows:
            entry = sum(mass*a*b for mass, a, b in zip(atoms, values[s], values[t]))
            if s == t:
                assert entry == 15**s.bit_count()
            elif (s | t) == ALL:
                assert entry == -(15**3)
            else:
                assert entry == 0
    # Ten complementary pairs, each with eigenvalues 0 and 2*15**3.
    assert sum(s.bit_count() == 3 for s in rows) // 2 == 10
    print("all 42 x 42 entries checked; complete base M3 is PSD with rank 32")

    sites = sorted(16*a + b for a in (0, 2, 5, 7, 10, 12) for b in (0, 2, 5))
    assert len(sites) == 18 and sites[:2] == [0, 2]
    assert all(isqrt(j-i)**2 != j-i for i, j in combinations(sites, 2))
    images = []
    for state in range(64):
        y = [(state >> i) & 1 for i in range(6)]
        images.append([y[0], 1-y[1], *(value for value in y[2:] for _ in range(4))])
    # Every physical containment moment, reduced to its distinct generators.
    for mask in range(64):
        selected = [(0, 1, 2, 6, 10, 14)[i] for i in bits(mask)]
        assert sum(mass*prod(x[i] for i in selected) for mass, x in zip(atoms, images)) >= 0
    moment = sum(mass*(2-x[0]-x[1])*x[0]*sum(x)**4 for mass, x in zip(atoms, images))
    bernoulli = P**2 * sum(comb(4, k)*P**k*(1-P)**(4-k)*(1+4*k)**4 for k in range(5))
    assert moment == bernoulli - 24*4**4*VAR**3 == Fraction(-389, 4096)
    print(f"{len(sites)} independent sites; all physical inclusion moments nonnegative")
    print(f"E[(2 - K_window) X_0 K^4] = {moment}")


if __name__ == "__main__":
    main()
