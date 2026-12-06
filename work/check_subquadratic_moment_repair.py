"""Check rotor gaps, exact Mobius coefficients, separated roots, and rational OR witnesses."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import factorial, isqrt, prod


def issquare(value):
    return value > 0 and isqrt(value)**2 == value


def lawful(bank):
    return all(not issquare(abs(a-b)) for a, b in combinations(bank, 2))


def graph(banks):
    groups = [i for i, bank in enumerate(banks) for _ in bank]
    coordinates = [x for bank in banks for x in bank]
    assert all(lawful(bank) for bank in banks)
    return coordinates, [(i, j) for i, j in combinations(range(len(groups)), 2)
                         if groups[i] != groups[j] and issquare(abs(coordinates[i]-coordinates[j]))]


def genuine_gaps():
    q, width = 797, 15*797
    candidates = [a+q*i for i in range(15) for a in range(q)
                  if a % 103 in range(8) and a+q*i < width]
    local = []
    for x in candidates:
        if all(not issquare(abs(x-y)) for y in local):
            local.append(x)
    coords, edges = graph([[x+h for x in local] for h in (0, 9*q*q, 25*q*q)])
    occupied = {x % q for x in coords}
    cuts = []
    for i in range(7):
        start, end = i*q//7, (i+1)*q//7
        cuts.append(next(c for c in range(start, end-10+1) if all(c+j not in occupied for j in range(10))))
    def sector(x):
        return sum(c < x % q for c in cuts) % len(cuts)
    for a, b in edges:
        rem = (coords[a]-coords[b]) % q
        assert min(rem, q-rem) <= 9
        assert sector(coords[a]) == sector(coords[b])
    print(f"three real windows: {len(coords)} lawful sites, {len(edges)} square edges, all preserved by seven cuts")


def finite_mobius():
    banks = [[x+h for x in (0, 2, 5, 7)] for h in (0, 36, 100)]
    coords, edges = graph(banks)
    size = len(coords)
    neigh = [0]*size
    for a, b in edges:
        neigh[a] |= 1 << b
        neigh[b] |= 1 << a
    alpha = [0]*(1 << size)
    for mask in range(1, 1 << size):
        bit = mask & -mask
        rest = mask ^ bit
        v = bit.bit_length()-1
        alpha[mask] = max(alpha[rest], 1+alpha[rest & ~neigh[v]])
    costs = [mask.bit_count()-alpha[mask] for mask in range(1 << size)]
    mobius = costs[:]
    for v in range(size):
        bit = 1 << v
        for mask in range(1 << size):
            if mask & bit:
                mobius[mask] -= mobius[mask ^ bit]
    for mask, coeff in enumerate(mobius):
        if not coeff:
            continue
        reached = frontier = mask & -mask
        while frontier:
            bit = frontier & -frontier
            frontier ^= bit
            fresh = mask & neigh[bit.bit_length()-1] & ~reached
            reached |= fresh
            frontier |= fresh
        assert reached == mask
    reconstruction = mobius[:]
    for v in range(size):
        bit = 1 << v
        for mask in range(1 << size):
            if mask & bit:
                reconstruction[mask] += reconstruction[mask ^ bit]
    assert reconstruction == costs
    print(f"all {1 << size} ternary-window occupancy costs reconstructed; all nonzero coefficients connected")


def separated_stars():
    jmax, level = 512, 4
    m = 25**level
    digits = [i for i in range(25) if i % 5 in (0, 2)]
    table = {(4+sum(x*25**i for i, x in enumerate(word))) % m for word in product(digits, repeat=level)}
    good = [z for z in range(m//2) if z*z % m in table and min(2*z, m-2*z) > 30*jmax]
    best = Counter(z//jmax for z in good).most_common(1)[0][0]
    base = best*jmax
    labels = [z-base for z in good if z//jmax == best]
    assert len(labels) >= 16
    r = 2000*m+base
    marks = [2*r*j+j*j for j in labels]
    assert len({b % m for b in marks}) == len(marks)
    for d in (1, 3):
        keep = [j for j in labels if d == 1 or j % d == labels[0] % d]
        shift = m*d*d
        seed = [0, 2, 5, 7, 10]
        left = [shift*e for e in seed]
        right = [shift*e + 2*r*j+j*j for e in seed for j in keep]
        assert lawful(left) and lawful(right)
        for i, a in enumerate(left):
            for j, b in enumerate(right):
                assert issquare(r*r+b-a) == (i == j//len(keep))
    print(f"modulus {m}: {len(good)} good square representatives, {len(labels)} leaves in one block, exact star copies")


def rational_witness():
    for degree in (1, 3, 10, 30):
        sites = [0, 1]+[16*i*i for i in range(1, degree+1)]
        signed = {x: Fraction(1, prod(x-y for y in sites if y != x)) for x in sites}
        weights = sum(w for w in signed.values() if w > 0)
        pos = {x:max(0, w)/weights for x,w in signed.items()}
        neg = {x:max(0,-w)/weights for x,w in signed.items()}
        assert sum(pos.values()) == sum(neg.values()) == 1
        for i in range(degree+1):
            def moment(law):
                return sum(w * (factorial(x)//factorial(x-i) if x >= i else 0) for x,w in law.items())
            assert moment(pos) == moment(neg)
        assert abs(pos[0]-neg[0])/2 > Fraction(1, 4)
    print("four exact signed rational witnesses through degree 30, complete-marginal star repair gap >1/4 each")


if __name__ == "__main__":
    genuine_gaps()
    finite_mobius()
    separated_stars()
    rational_witness()
