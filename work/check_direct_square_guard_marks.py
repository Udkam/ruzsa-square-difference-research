"""Checks for direct-square-guards-and-indirect-prefix-marks.md."""

from fractions import Fraction
from math import isqrt, log, log1p

from check_first_square_capacity_increment import clique_search


def edges(width):
    return [sum(1 << j for j in range(width) if i != j and isqrt(abs(i-j))**2 == abs(i-j))
            for i in range(width)]


def independent(mask, adjacency):
    return all(not (mask >> x & 1 and adjacency[x] & mask) for x in range(len(adjacency)))


def submasks(mask):
    part = mask
    while True:
        yield part
        if not part:
            break
        part = (part-1) & mask


def finite_mark_checks():
    checks = 0
    for width in range(3, 10):
        adjacency = edges(width)
        for cut in range(1, width):
            old = (1 << cut)-1
            tails = range(cut, width)
            guard = 0
            chi = 1
            for y in tails:
                neighbors = adjacency[y] & old
                guard |= neighbors
                for x in range(cut):
                    if neighbors >> x & 1:
                        chi = max(chi, 1+(adjacency[x] & neighbors).bit_count())
            old_sets = [m for m in submasks(old) if independent(m, adjacency)]
            for z in (Fraction(1, 2), Fraction(1), Fraction(2)):
                weights = {m: z**m.bit_count() for m in old_sets}
                den = sum(weights.values())
                m_free = sum(w*sum(not (a & adjacency[y]) for y in tails)
                             for a, w in weights.items())/den
                for p in (Fraction(1, 4), Fraction(1, 2), Fraction(3, 4)):
                    direct_sum = thinning_sum = 0
                    for a, w in weights.items():
                        g = a & guard
                        for c in submasks(g):
                            count = c.bit_count()
                            probability = p**count*(1-p)**(g.bit_count()-count)
                            direct_sum += w*probability*sum(not (c & adjacency[y]) for y in tails)
                        thinning_sum += w*sum((1-p)**(a & adjacency[y]).bit_count() for y in tails)
                    assert direct_sum == thinning_sum
                    eps = float(1-p)
                    chi_entropy = 2*(1+log(float(z)*chi/log1p(float(z))))
                    theta = min(chi*log1p(eps*float(z))/log1p(float(z)), eps**(1/chi_entropy))
                    h = len(tails)
                    assert float(m_free) <= float(direct_sum/den) + 1e-10
                    assert float(direct_sum/den) <= h*(float(m_free)/h)**(1-theta) + 1e-10
                    checks += 1
    print(f"{checks} exact direct-mark thinning identities; both analytic bounds pass numerically.")


def exact_prefix():
    _, cliques, extendable = clique_search(97)
    old, new = (1 << 92)-1, (1 << 97)-1
    assert not extendable(old, 24) and not extendable(new, 25)
    old_max = list(cliques(old, 23))
    new_max = list(cliques(new, 24))
    assert len(old_max) == 4 and len(new_max) == 13
    chosen = sum(1 << x for x in (13, 26, 65, 78))
    assert all((mask & chosen) == chosen and mask & 1 for mask in old_max)
    assert all(not (mask & chosen) and mask & 1 for mask in new_max)
    adj = edges(97)
    tail = new ^ old
    assert {x for x in (13, 26, 65, 78) if adj[x] & tail} == {13, 78}
    assert {mask & tail for mask in new_max} == {(1 << 94) | (1 << 96)}
    assert all(all(mask & adj[y] for y in range(92, 97)) for mask in old_max)
    assert Fraction(15, 16) + Fraction(1, 16)*Fraction(1, 4) == Fraction(61, 64)
    print("I92 to I97: all 4 old, 13 new maxima and all four direct/indirect labels verified.")


if __name__ == "__main__":
    finite_mark_checks()
    exact_prefix()
