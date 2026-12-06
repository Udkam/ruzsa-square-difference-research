"""Verify the Fourier table grouping with integer Ramanujan energies."""

from collections import Counter
from fractions import Fraction
from math import isqrt


def divisors(n):
    small = [d for d in range(1,isqrt(n)+1) if n%d == 0]
    return small + [n//d for d in reversed(small) if d*d != n]


def energy(points, modulus):
    counts = Counter(x%modulus for x in points)
    return modulus*sum(n*n for n in counts.values())


def check(n, points, q0):
    qs = range(q0,2*q0)
    ds = sorted({d for q in qs for d in divisors(q*q)})
    primitive = {}
    for d in ds:
        primitive[d] = energy(points,d) - sum(primitive[s] for s in divisors(d) if s != d)
        assert primitive[d] >= 0
    group = {d: next(m for m in range(1,2*q0) if m*m%d == 0) for d in ds}
    for d,m in group.items():
        assert all((q*q%d == 0) == (q%m == 0) for q in qs)
    exact = sum(Fraction(energy(points,q*q),q*q) for q in qs)
    grouped = sum(v*sum(Fraction(1,q*q) for q in qs if q%group[d] == 0)
                  for d,v in primitive.items())
    assert exact == grouped
    for r in range(1,q0+1):
        coarse = sum(v*sum(Fraction(1,q*q) for q in qs if q%group[d] == 0)
                     for d,v in primitive.items() if group[d] <= r)
        majorant = sum(Fraction(2*energy(points,m*m),q0*m) for m in range(1,r+1))
        assert coarse <= majorant
        fine = sum(v for d,v in primitive.items() if group[d] > r)
        assert exact-coarse <= Fraction(2,q0*r)*fine
        assert fine <= (16*q0**4+13*n)*len(points)


if __name__ == '__main__':
    count = 0
    for n in (33,97,173,311):
        for offset in range(5):
            points = []
            for i in range(offset,n):
                if i%7 not in {offset%7,(offset+1)%7} and all(isqrt(i-j)**2 != i-j for j in points):
                    points.append(i)
            for q0 in range(2,10):
                check(n,points,q0)
                count += 1
    print(f'{count} exact rational decompositions; all cutoff and energy bounds verified')
