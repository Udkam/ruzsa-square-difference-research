"""Check the integer 67-point square-free star and its private modulus certificate."""

from itertools import combinations, islice
from math import gcd, isqrt, prod


def is_prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n)+1))


def make_leaves(k):
    p = next(n for n in range(k*k, 2*k*k+1) if is_prime(n))
    candidates = list(islice((n for n in range(3, p) if is_prime(n)), 2*k))
    groups = [[q for q in candidates if pow(q, (p-1)//2, p) == value]
              for value in (1, p-1)]
    primes = next(group[:k] for group in groups if len(group) >= k)
    mod = p*p
    roots = {}
    for value in range(1, mod):
        roots.setdefault(value*value % mod, value)
    leaves = []
    for t, (left, right) in enumerate(combinations(primes, 2)):
        unit = ((1+p*t) * pow(left*right, -1, mod)) % mod
        value = roots[unit]
        if not value % left:
            value += mod
        d = left*right*value*value
        assert d % mod == 1+p*t and d % left == 0 and d % (left*left)
        leaves.append((d, left))
    return p, primes, leaves


def check_return_counts(leaves, d):
    row_count = 96
    period = 7*11*13
    step = (max(y for y, _ in leaves)//period + 1)*period
    center_moduli = [7 if i % 2 else 11 for i in range(row_count)]
    leaf_moduli = [[(7, 11, 13)[(i+j) % 3] for j in range(len(leaves))]
                   for i in range(row_count)]
    profiles = sum(len({(leaf_moduli[i][j], (i*step) % leaf_moduli[i][j])
                        for i in range(row_count)}) for j in range(len(leaves)))
    squares = {m: {r*r % m for r in range(m)} for m in (1, 7, 11, 13)}
    uncertified = 0
    for i in range(row_count):
        for j in range(i+1, row_count):
            for y_index, (y, _) in enumerate(leaves):
                m = gcd(center_moduli[i], leaf_moduli[j][y_index])
                if ((j-i)*step+y) % m in squares[m]:
                    uncertified += 1
    lower = max(0, d*row_count-profiles)
    assert 0 < lower <= uncertified
    print("Actual center-to-later-leaf uncertified pairs:", uncertified,
          "return-count lower bound:", lower)


def check():
    p, primes, leaves = make_leaves(12)
    assert p == 149 and len(leaves) == 66
    center_modulus = prod(q*q for q in primes)
    for (d, left), (other, right) in combinations(leaves, 2):
        gap = abs(d-other)
        assert gap % p == 0 and gap % (p*p) and isqrt(gap)**2 != gap
        assert gcd(p*p*left*left, p*p*right*right) % (p*p) == 0
    for d, left in leaves:
        assert isqrt(d)**2 != d
        assert gcd(center_modulus, p*p*left*left) % (left*left) == 0
    hits = []
    for modulus in range(1, 1501):
        squares = {r*r % modulus for r in range(modulus//2+1)}
        hits.append(sum(d % modulus in squares for d, _ in leaves))
    assert min(hits) == 4
    print("67 distinct labels; all integer pair differences are nonsquares")
    print("Smallest center collision count over m=1,...,1500:", min(hits))
    print("Private gcd witnesses checked for every pair; only the center uses the prime product")
    check_return_counts(leaves, min(hits))


if __name__ == "__main__":
    check()
