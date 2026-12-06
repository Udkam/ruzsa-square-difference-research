"""Check square-root separation and actual CRT examples across compressions."""

from itertools import combinations, product
from math import isqrt, prod

from check_first_square_capacity_increment import clique_search


def square(n):
    return n >= 0 and isqrt(n)**2 == n


def gap_bound(m, c, t):
    return m*(t*t-c*c)**2 // (2*c*c*t*t)


def check_local_identities():
    shared = separated = 0
    for m in range(2, 20):
        for d in range(1, 50):
            for e in range(1-m, m):
                if not e:
                    continue
                roots = [(c, isqrt(e+m*c*c*d)) for c in range(1, 8)
                         if square(e+m*c*c*d)]
                for (c, r), (t, s) in combinations(roots, 2):
                    norm = (t*t-c*c)*e
                    assert (t*r-c*s)*(t*r+c*s) == norm
                    assert t*r+c*s <= abs(norm)
                    if d >= 2 or c >= 2:
                        assert 2*c*c*t*t*d < m*(t*t-c*c)**2
                    shared += 1
                separated += len(roots) == 1
    return shared, separated


def example(factors, primes, seed):
    prime_product = prod(primes)
    weights = [(prime_product//p)**2 for p in primes]
    m = 1
    while m < 2*len(primes)*prime_product**2:
        m *= 4
    q = next(q for q in range(m, m+prime_product)
             if all((4*q-5*c) % p == 0 for c, p in zip(factors, primes)))
    b = q*q
    gap = 2 + max(gap_bound(m, c, t) for c, t in combinations(factors, 2))
    span = 0
    high_steps = []
    for p, c, weight in zip(primes, factors, weights):
        def high(k):
            return 2*k+m*c*c*k*k

        residue = next(k for k in range(p*p) if (1+m*b*high(k)) % (p*p) == p)
        min_k = gap+span+1
        k = min_k + (residue-min_k) % (p*p)
        increment = high(k)
        assert 1+m*c*c*increment == (1+m*c*c*k)**2
        assert (1+m*b*increment) % (p*p) == p
        assert weight*increment > gap+span
        high_steps.append(weight*increment)
        span += weight*increment*(p-1)
    top_stride = (prime_product*(gap+span+1))**2
    coordinates = []
    for digits in product(*(range(p) for p in primes)):
        x = sum(i*w for i, w in zip(digits, weights))
        z = sum(i*step for i, step in zip(digits, high_steps))
        assert 0 <= x < m
        coordinates.extend((x, z+top_stride*u) for u in seed)

    edge_counts = [0 for _ in factors]
    original_pairs = 0
    for (x, z), (xx, zz) in combinations(sorted(coordinates, key=lambda p: p[1]), 2):
        assert zz-z > gap
        assert not square(xx-x+m*b*(zz-z))
        flags = [square(xx-x+m*c*c*(zz-z)) for c in factors]
        assert sum(flags) <= 1
        for i, flag in enumerate(flags):
            edge_counts[i] += flag
        original_pairs += 1

    _, _, extendable = clique_search(max(primes))
    capacities = [
        max(k for k in range(p//2+2) if extendable((1 << p)-1, k))
        for p in primes
    ]
    minimum_planted_edges = [
        (len(coordinates)//p) * sum(p-r*r for r in range(1, isqrt(p-1)+1))
        for p in primes
    ]
    assert all(e >= f for e, f in zip(edge_counts, minimum_planted_edges))
    assert len(coordinates) == len(seed)*prime_product
    return len(coordinates), original_pairs, edge_counts, capacities


if __name__ == "__main__":
    print("Shared root identities and one-root cells:", check_local_identities())
    print("Points, original pairs, compressed edges, exact progression capacities:")
    print(example((1, 2), (7, 11), (0, 2, 5)))
    print(example((1, 3, 4), (7, 11, 13), (0,)))
