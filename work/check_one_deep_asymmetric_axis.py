"""Verify binary circulant sectors, private depths, and interval weights."""

from functools import lru_cache
from fractions import Fraction
from math import atan, gamma, pi, prod, sin, sqrt
from random import Random

import numpy as np

from check_ordered_paley_private_periods import handle, kernel, local_square


@lru_cache
def binary_kernel(depth, rate):
    if depth == 0:
        return np.array([1.0])
    if depth == 1:
        return np.array([1.0, rate-1])
    if depth == 2:
        return np.array([1.0, rate-1, 0.0, 0.0])
    tail = binary_kernel(depth-2, rate)
    values = np.zeros(2**depth)
    values[::4] = tail
    values[1::8] = (rate-1)*tail.sum()/2**(depth-3)
    return values


def binary_angle(rate):
    skew = rate-1
    alternating = (2-rate)/rate
    return max(atan(skew), atan(skew/(sqrt(2)*alternating-skew)))


def check_binary():
    residues = entries = normalized = 0
    for rate in (1, 1.19, 1.25, sqrt(2)):
        for depth in range(1, 9):
            row = binary_kernel(depth, rate)
            modulus = 2**depth
            squares = {r*r % modulus for r in range(modulus)}
            assert row[0] == 1 and row.min() >= 0
            assert all(row[d] == 0 for d in range(modulus) if d not in squares)
            assert abs(row.sum()-rate**((depth+1)//2)) < 1e-10
            values = np.fft.fft(row)
            assert abs(values[modulus//2]-(2-rate)/rate*row.sum()) < 1e-10
            assert np.max(np.abs(np.angle(values))) <= binary_angle(rate) + 1e-10
            for e in range(depth+1):
                class_sum = row[::2**e].sum()
                h = row.sum()/(2**e*class_sum)
                assert abs(h-rate**((e+1)//2)/2**e) < 1e-10
                normalized += 1
            residues += len(squares)
            entries += modulus
    return residues, entries, normalized


def time_weight(i, j, alpha):
    a,b = i
    c,d = j
    def integral(x):
        return max(0,x)**(2-alpha)
    return (integral(d-a)-integral(c-a)-integral(d-b)+integral(c-b))/((1-alpha)*(2-alpha))


def norm_bound(alpha):
    dual = 2*(9/(2-alpha)+4/alpha)
    fourier = gamma(1-alpha)*sin(pi*alpha/2)
    return dual/(2*pi*fourier*(1-alpha)*(2-alpha))


def arithmetic_kernel(rows, binary_rate, tau):
    primes = set().union(*(depths for _,depths,_ in rows))
    n = len(rows)
    result = np.ones((n,n))
    weights = np.ones(n)
    for p in primes:
        depths = [profile.get(p,0) for _,profile,_ in rows]
        deepest = max(depths)
        mod = p**deepest
        indices = np.arange(mod)
        if p == 2:
            circulant = binary_kernel(deepest,binary_rate)
            base = circulant[(indices[None,:]-indices[:,None]) % mod]
            local_handles = [binary_rate**((e+1)//2)/p**e for e in depths]
        else:
            base = kernel(p,deepest,tau)
            local_handles = [handle(p,e,tau) for e in depths]
        masks = np.array([indices % p**e == residue % p**e
                          for (residue,_,_),e in zip(rows,depths)],dtype=float)
        local = masks @ base @ masks.T
        result *= local/np.sqrt(np.outer(np.diag(local),np.diag(local)))
        weights *= local_handles
    return result,weights


def compatible(i,j):
    x,ex,(a,b) = i
    y,ey,(c,d) = j
    shared = [(p,min(ex[p],ey[p])) for p in ex.keys() & ey.keys()]
    if d > a and all(local_square(y-x,p,e) for p,e in shared):
        return False
    if b > c and all(local_square(x-y,p,e) for p,e in shared):
        return False
    return True


def check_layout(rows,alpha,binary_rate,tau):
    kernel,weights = arithmetic_kernel(rows,binary_rate,tau)
    times = np.array([[time_weight(i[2],j[2],alpha) for j in rows] for i in rows])
    lengths = np.array([b-a for _,_,(a,b) in rows])
    diagonal = lengths**(2-alpha)/((1-alpha)*(2-alpha))
    assert np.allclose(np.diag(times),diagonal)
    physical = kernel*times/np.sqrt(np.outer(diagonal,diagonal))
    z = np.sqrt(weights*lengths**alpha)
    assert np.linalg.eigvalsh((physical+physical.T)/2-np.outer(z,z)/norm_bound(alpha))[0] > -1e-9
    chosen = []
    for i,row in enumerate(rows):
        if all(compatible(row,rows[j]) for j in chosen):
            chosen.append(i)
    side = physical[np.ix_(chosen,chosen)]
    assert np.allclose(side,np.eye(len(chosen)))
    assert np.sum(weights[chosen]*lengths[chosen]**alpha) <= 1+1e-9
    return len(chosen)


def check_two_axis_bound():
    r2, r3 = Fraction(33,25), Fraction(194,125)
    assert r2**5 > 4 and r3**5 > 9
    lower_sqrt2 = Fraction(707,500)
    upper_sqrt3 = Fraction(26,15)
    lower_sqrt5 = Fraction(11,5)
    assert lower_sqrt2**2 < 2 < upper_sqrt3**2
    assert Fraction(61,20)**2 < 5+2*lower_sqrt5 and lower_sqrt5**2 < 5
    t2 = (r2-1)/(lower_sqrt2*(2-r2)/r2-(r2-1))
    t3 = upper_sqrt3*(r3-1)/(3-r3)
    q2, q3 = Fraction(157,200), Fraction(2,3)
    assert max(r2-1,t2) < q2 and t3 < q3 and q2*q3 < 1
    assert (q2+q3)/(1-q2*q3) == Fraction(871,286) < Fraction(61,20)


if __name__ == "__main__":
    check_two_axis_bound()
    print("Rational angle bound for the two-axis exponent 4/5 verified.")
    print("Binary square residues, cyclic entries, private-depth normalizations:",check_binary())
    rng = Random(929365)
    selected = 0
    for case in range(160):
        mode = case % 4
        alpha,binary_rate,tau = (
            (0.75,sqrt(2),1),(0.5,sqrt(2),1),(0.75,1.25,2.5),(0.75,sqrt(2),1))[mode]
        rows = []
        for _ in range(12):
            depths = {5:rng.randint(1,3)}
            if mode in (0,2):
                depths[2] = rng.randint(1,5)
            if mode in (1,2):
                depths[3] = rng.randint(1,3)
            if mode == 2:
                depths[7] = rng.randint(1,2)
            if mode == 3:
                p = rng.choice((3,7,11))
                depths[p] = rng.randint(1,2)
            a,b = sorted(rng.sample(range(21),2))
            rows.append((rng.randrange(300),depths,(a/20,b/20)))
        selected += check_layout(rows,alpha,binary_rate,tau)
    print("Geometry-weighted layouts, compatible retained rows:",160,selected)
