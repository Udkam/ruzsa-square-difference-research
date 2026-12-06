"""Exact small modular independence, digit slices, and ordered modulus histories."""

from collections import Counter
from itertools import combinations, product
from math import comb, prod


def factors(n):
    result = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            result[p] = result.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        result[n] = 1
    return result


def capacity(m):
    forbidden = {d for x in range(m) for d in (x * x % m, -x * x % m)}
    adj = [sum(1 << y for y in range(m) if (y - x) % m not in forbidden)
           for x in range(m)]
    best = 1

    def search(nodes, size):
        nonlocal best
        if size + nodes.bit_count() <= best:
            return
        colors = []
        remaining = nodes
        color = 0
        while remaining:
            color += 1
            available = remaining
            while available:
                bit = available & -available
                v = bit.bit_length() - 1
                colors.append((v, color))
                remaining ^= bit
                available &= remaining & ~adj[v]
        for v, bound in reversed(colors):
            if size + bound <= best:
                return
            best = max(best, size + 1)
            search(nodes & adj[v], size + 1)
            nodes ^= 1 << v

    search(adj[0], 1)  # A translate of every nonempty optimum contains zero.
    return best


def check_slices(v):
    primes = tuple(factors(v))
    mod = v * v
    sq_low = {x * x % v for x in range(v)}
    sq_wide = {x * x % mod for x in range(mod)}
    weights = [mod // (p * p) * pow(mod // (p * p), -1, p * p) for p in primes]
    tests = 0
    for ys in product(*(range(p) for p in primes)):
        physical = [sum(w * (x + p * y) for p, w, x, y in zip(primes, weights, xs, ys)) % mod
                    for xs in product(*(range(p) for p in primes))]
        for a, b in product(physical, repeat=2):
            assert ((b - a) % mod in sq_wide) == ((b - a) % v in sq_low)
            tests += 1
    for diff in range(v, mod, v):
        assert diff not in sq_wide and -diff % mod not in sq_wide
    return tests


if __name__ == "__main__":
    vals = {m: capacity(m) for m in range(1, 81)}
    for m in range(1, 19):
        sq = {x * x % m for x in range(m)}
        check = max(len(c) for k in range(min(vals[m] + 1, m) + 1)
                    for c in combinations(range(m), k)
                    if all((x - y) % m not in sq and (y - x) % m not in sq
                           for x, y in combinations(c, 2)))
        assert check == vals[m]
    for m, a in vals.items():
        v = prod(p for p, k in factors(m).items() if p != 2 and k == 1)
        assert a <= (m // v) * vals[v]
        if m * m in vals and all(p != 2 and k == 1 for p, k in factors(m).items()):
            assert vals[m * m] == m * a
    checks = sum(check_slices(v) for v in (3, 5, 7, 11, 15, 21, 33, 35))
    intervals = (2, 3, 5, 5)
    history = Counter(prod(qs) for qs in product(*(range(n, 2 * n) for n in intervals)))
    assert sum(history.values()) == prod(intervals)
    for q, multiplicity in history.items():
        assert multiplicity <= prod(comb(a + len(intervals) - 1, a) for a in factors(q).values())
    print(f"Full-factor slicing bound for {len(vals)} exact moduli; independent subset enumeration through 18.")
    print(f"{checks} directed square comparisons in all fixed-digit cells of eight odd squarefree roots.")
    print(f"{sum(history.values())} ordered root histories, {len(history)} distinct products; all multiplicity bounds hold.")
