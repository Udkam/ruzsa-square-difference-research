"""Check the Paley kernels, depth marginals and ordered sector budget."""

from functools import lru_cache
from itertools import product
from math import ceil, log2, prod, sqrt, tan, atan
from random import Random

import numpy as np


def character(value, prime):
    value %= prime
    if not value:
        return 0
    return 1 if pow(value, (prime-1)//2, prime) == 1 else -1


def local_square(diff, prime, exponent):
    if not exponent:
        return True
    if prime == 2:
        modulus = 2**exponent
        return any(root*root % modulus == diff % modulus for root in range(modulus))
    d = diff % (prime**exponent)
    if not d:
        return True
    valuation = 0
    while d % prime == 0:
        d //= prime
        valuation += 1
    return valuation % 2 == 0 and character(d, prime) == 1


def parameter(prime, tau):
    return sqrt(prime)*(tau if prime % 4 == 3 else 1)


@lru_cache
def kernel(prime, depth, tau):
    if depth == 0:
        return np.ones((1, 1))
    if prime == 2:
        return np.eye(2**depth)
    a = parameter(prime, tau)
    first = np.array([[1+character(y-x, prime) for y in range(prime)] for x in range(prime)],
                     dtype=float)
    if depth == 1:
        return (first+a*np.eye(prime))/(1+a)
    inner = kernel(prime, depth-2, tau)
    width = prime**depth
    off_scale = inner[0].sum() /(prime**(depth-1)*(1+a))
    result = np.zeros((width, width))
    for lo_x in range(prime):
        x0 = np.arange(lo_x, width, prime)
        for lo_y in range(prime):
            if lo_x != lo_y:
                y0 = np.arange(lo_y, width, prime)
                result[np.ix_(x0, y0)] = off_scale*first[lo_x, lo_y]
    for residue in range(prime**2):
        positions = np.arange(residue, width, prime**2)
        result[np.ix_(positions, positions)] = inner
    return result


def handle(prime, depth, tau):
    if prime == 2:
        return 2.0**(-depth)
    a = parameter(prime, tau)
    return ((prime+a)/(1+a))**((depth+1)//2)/prime**depth


def matrix_for_rows(rows):
    n = len(rows)
    primes = set().union(*(depths for _, depths in rows))
    k = max(sum(p % 4 == 3 for p in depths) for _, depths in rows)
    levels = ceil(log2(2*n))
    tau = 4*max(1, k)*levels
    h = np.array([prod(handle(p, e, tau) for p, e in depths.items()) for _, depths in rows])
    matrix = np.ones((n,n))
    for prime in primes:
        deepest = max(depths.get(prime,0) for _, depths in rows)
        original = kernel(prime, deepest, tau)
        indices = np.arange(prime**deepest)
        masks = np.array([indices % prime**depths.get(prime,0) == residue % prime**depths.get(prime,0)
                          for residue, depths in rows], dtype=float)
        local = masks @ original @ masks.T
        normalizer = np.sqrt(np.diag(local))
        matrix *= local / np.outer(normalizer, normalizer)
    return matrix, h, k, tau


def check_ordered_rows(rows, rng):
    matrix, h, k, tau = matrix_for_rows(rows)
    n = len(rows)
    assert np.allclose(np.diag(matrix), 1) and np.min(matrix) >= 0
    tested_edges = 0
    compatible_rows = []
    for i, (x, xe) in enumerate(rows):
        add = True
        for j in range(i):
            y, ye = rows[j]
            failure = all(local_square(x-y, p, min(xe[p], ye[p])) for p in xe.keys() & ye.keys())
            if not failure:
                assert matrix[j,i] == 0
                tested_edges += 1
            elif j in compatible_rows:
                add = False
        if add:
            compatible_rows.append(i)

    sym = (matrix+matrix.T)/2
    skew = (matrix-matrix.T)/2
    z = np.sqrt(h)
    assert np.linalg.eigvalsh(sym-np.outer(z,z))[0] > -1e-9
    eigen, basis = np.linalg.eigh(sym)
    nonzero = eigen > 1e-9
    scaled = basis[:,nonzero] / np.sqrt(eigen[nonzero])
    assert np.linalg.norm(scaled.T @ skew @ scaled,2) <= tan(k*atan(1/tau)) + 1e-8
    for u in [z, np.ones(n), np.array([rng.random() for _ in range(n)])]:
        left = (z @ u)**2
        right = 2*(u @ u) + 4*u @ np.triu(matrix, 1) @ u
        assert left <= right + 1e-9
    compatible_matrix, compatible_h, _, _ = matrix_for_rows([rows[i] for i in compatible_rows])
    assert np.max(np.triu(compatible_matrix,1)) <= 1e-9
    assert compatible_h.sum() <= 2 + 1e-9
    return tested_edges, len(compatible_rows)


def check_local_kernels():
    checks = pairs = averages = 0
    for p, deepest in ((2,5),(3,4),(5,3),(7,2),(11,1)):
        for depth in range(1,deepest+1):
            tau = 8
            matrix = kernel(p, depth, tau)
            assert np.allclose(np.diag(matrix),1) and np.min(matrix) >= 0
            assert np.allclose(matrix @ matrix.T, matrix.T @ matrix)
            expected = p**depth*handle(p, depth, tau)
            assert np.allclose(np.sum(matrix, axis=1),expected)
            width = p**depth
            assert all(matrix[x,y] == 0 for x,y in product(range(width),repeat=2)
                       if not local_square(y-x,p,depth))
            for exponent in range(depth+1):
                for c in range(min(p**exponent,11)):
                    ids = np.arange(c,width,p**exponent)
                    norm_sq = matrix[np.ix_(ids,ids)].mean()
                    assert abs(expected/width/norm_sq-handle(p,exponent,tau)) < 1e-10
                    averages += 1
            checks += 1
            pairs += width*width
    return checks,pairs,averages


if __name__ == "__main__":
    print("Local kernels, entries, normalized class averages:",check_local_kernels())
    rng = Random(8102591)
    edges = retained = 0
    for case in range(120):
        rows = []
        for residue in sorted(rng.sample(range(200),15)):
            depth = {5: rng.randint(1,3)}
            if case % 2 == 0:
                depth[2] = rng.randint(1,4)
            if case % 3 != 0:
                p = rng.choice((3,7,11,19,23))
                depth[p] = rng.randint(1,3) if p == 3 else 1
            rows.append((residue,depth))
        e,r = check_ordered_rows(rows,rng)
        edges += e
        retained += r
    print("Ordered private layouts, witnessed zero entries, compatible retained rows:",120,edges,retained)
