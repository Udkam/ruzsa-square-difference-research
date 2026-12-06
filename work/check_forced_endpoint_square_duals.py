"""Finite checks for forced-endpoint-square-duals.md; standard library only."""

from collections import Counter
from functools import lru_cache
from itertools import combinations
from math import gcd, isqrt


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def shell(n):
    return [p for p in range(2, isqrt(n // 2) + 1) if 3 * p * p >= n and prime(p)]


def independence_solver(n):
    adj = [sum(1 << y for y in range(n) if y != x and isqrt(abs(y - x)) ** 2 == abs(y - x))
           for x in range(n)]

    @lru_cache(None)
    def alpha(mask):
        if not mask:
            return 0
        active = (x for x in range(n) if mask & (1 << x))
        v = max(active, key=lambda x: (mask & adj[x]).bit_count())
        if not (mask & adj[v]):
            return mask.bit_count()
        rest = mask ^ (1 << v)
        return max(alpha(rest), 1 + alpha(rest & ~adj[v]))

    return adj, alpha


def test_endpoints():
    prev = 0
    jumps = []
    for n in range(1, 43):
        adj, alpha = independence_solver(n)
        full = (1 << n) - 1
        best = alpha(full)
        if best > prev:
            assert alpha(full ^ 1) < best and alpha(full ^ (1 << (n - 1))) < best
            for root in shell(n):
                x = root * root
                assert 1 + alpha(full & ~(adj[x] | (1 << x))) < best
            jumps.append(n)
        prev = best
    return jumps


def test_residues():
    for q in range(1, 121):
        modulus = q * q
        counts = Counter(x * x % modulus for x in range(modulus) if gcd(x, q) == 1)
        omega = sum(q % p == 0 for p in range(2, q + 1) if prime(p))
        assert all(c <= 2 ** (omega + 1) for c in counts.values())


def test_windows():
    n = 108
    roots = shell(n)
    positions = {r * r for r in roots}
    count = 0
    for q in range(1, isqrt(n - 1) + 1):
        q2 = q * q
        for a in range(n):
            for w in range(1, 2 + (n - 1 - a) // q2):
                hi = a + (w - 1) * q2
                expected = sum(a <= r * r <= hi and (r * r - a) % q2 == 0 for r in roots)
                actual = len(positions.intersection(range(a, hi + 1, q2)))
                assert expected == actual
                count += 1
    return count


if __name__ == "__main__":
    jumps = test_endpoints()
    test_residues()
    for n in (10 ** 4, 10 ** 6, 10 ** 8):
        roots = shell(n)
        assert all(isqrt(y * y - x * x) ** 2 != y * y - x * x for x, y in combinations(roots, 2))
    print(f"Verified forced endpoints and prime-square exclusion at {len(jumps)} jumps through N=42.")
    print(f"Checked unit-root multiplicities for q=1,...,120 and {test_windows()} windows.")
    print("Prime-square independence verified at N=10^4, 10^6, and 10^8.")
