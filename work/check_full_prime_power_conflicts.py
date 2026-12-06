"""Exact real-point checks of full square tests and depth projection."""

from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, product
from math import gcd, isqrt, prod

from check_stable_thin_wing_square_cuts import exact_intervals


@lru_cache(maxsize=None)
def square_residues(p, depth):
    modulus = p ** depth
    return frozenset(x * x % modulus for x in range(modulus))


def passes(difference, p, depth):
    return difference % (p ** depth) in square_residues(p, depth)


def prime_exponent(value, prime):
    exponent = 0
    while value % prime == 0:
        exponent += 1
        value //= prime
    return exponent


def increment(difference, prime, depth):
    if depth == 1:
        return 2 * passes(difference, prime, 1) - 1
    return 2 * (passes(difference, prime, depth) - passes(difference, prime, depth - 1))


def check_prime_steps():
    checks = clipped = 0
    for p, a in product((3, 5, 7, 11), range(2, 5)):
        losses = {d for d in range(p ** a) if increment(d, p, a) == -2}
        assert len(losses) == (p - 1 if a % 2 == 0 else (p - 1) // 2)
        assert all(d and prime_exponent(d, p) == a - 1 for d in losses)
        assert all(increment(d, p, a) in (0, -2) for d in range(p ** a))
        checks += p ** a
    for p, cap, extra in product((2, 3, 5, 7), (1, 2, 3, 4), (1, 2)):
        if p ** (cap + extra) > 20_000:
            continue
        divisor = p ** (cap if p != 2 else max(cap - 2, 0))
        for d in range(p ** (cap + extra)):
            if passes(d, p, cap) and not passes(d, p, cap + extra):
                assert d % divisor == 0
                clipped += 1
    assert passes(20, 2, 4) and not passes(20, 2, 5) and prime_exponent(20, 2) == 2
    return checks, clipped


def check_expansion(points, labels, primes):
    exponents = {m: tuple(prime_exponent(m, p) for p in primes) for m in set(labels.values())}
    heights = [max(es[i] for es in exponents.values()) for i in range(len(primes))]
    halves = (points, points[: len(points) // 2])
    counts = 0
    for left, right in (halves, halves[::-1], (points, points)):
        direct = 0
        for x, y in product(left, right):
            if x >= y:
                continue
            shared = tuple(map(min, exponents[labels[x]], exponents[labels[y]]))
            if all(passes(y - x, p, a) for p, a in zip(primes, shared)):
                direct += 1 << sum(a > 0 for a in shared)
        expanded = 0
        for term in product(*(range(a + 1) for a in heights)):
            q = prod(p ** a for p, a in zip(primes, term))
            kernels = [(p, a) for p, a in zip(primes, term) if a]
            xs = [x for x in left if labels[x] % q == 0]
            ys = [y for y in right if labels[y] % q == 0]
            expanded += sum(
                prod(increment(y - x, p, a) for p, a in kernels)
                for x, y in product(xs, ys) if x < y
            )
            counts += 1
        assert direct == expanded
    return counts


def check_projection(points, labels, caps):
    reduced = {
        x: m // prod(p ** max(0, prime_exponent(m, p) - bound) for p, bound in caps.items())
        for x, m in labels.items()
    }
    depths = {
        p: (bound, p ** (bound if p != 2 else max(bound - 2, 0)))
        for p, bound in caps.items()
    }
    buckets = {
        p: Counter(x % modulus for x in points if prime_exponent(labels[x], p) > bound)
        for p, (bound, modulus) in depths.items()
    }
    post = defaultdict(Counter)
    old = after = added = 0
    for x, y in combinations(points, 2):
        a, b = labels[x], labels[y]
        u, v = reduced[x], reduced[y]
        before_mod, after_mod = gcd(a, b), gcd(u, v)
        before = (a, x % a) != (b, y % b) and any(
            z * z % before_mod == (y - x) % before_mod for z in range(before_mod)
        )
        after_pair = (u, x % u) != (v, y % v) and any(
            z * z % after_mod == (y - x) % after_mod for z in range(after_mod)
        )
        old += before
        after += after_pair
        target = (v, y % v)
        post[target]["old"] += before
        post[target]["after"] += after_pair
        if after_pair and not before:
            assert any(
                prime_exponent(before_mod, p) > bound and (y - x) % modulus == 0
                for p, (bound, modulus) in depths.items()
            )
            added += 1
    upper = sum(n * (n - 1) // 2 for b in buckets.values() for n in b.values())
    assert after <= old + added <= old + upper
    for (v, c), count in post.items():
        targets = [y for y in points if reduced[y] == v and y % v == c]
        tail = sum(
            max(buckets[p].values(), default=0) * sum(prime_exponent(labels[y], p) > bound for y in targets)
            for p, (bound, _) in depths.items()
        )
        assert count["after"] <= count["old"] + tail
    return added, len(post)


if __name__ == "__main__":
    _, hosts = exact_intervals(61)
    levels, losses = check_prime_steps()
    expansions = layouts = added = rows = 0
    for n, scale in product((17, 25, 34, 46, 61), (1, 4, 9)):
        points = sorted(scale * x for x in hosts[n])
        assert all(isqrt(y - x) ** 2 != y - x for x, y in combinations(points, 2))
        labels = {x: (3, 9, 27, 15, 45, 25, 175)[i % 7] for i, x in enumerate(points)}
        expansions += check_expansion(points, labels, (3, 5, 7))
        for moduli in ((3, 9, 27, 45, 25), (4, 16, 32, 64, 144)):
            labelled = {x: moduli[i % len(moduli)] for i, x in enumerate(points)}
            for cap in (1, 2, 3, 4):
                missed, checked = check_projection(points, labelled, {2: cap, 3: cap, 5: cap})
                added += missed
                rows += checked
                layouts += 1
    print(f"{levels} exact odd-prime increments and {losses} depth-loss residues")
    print(f"{expansions} heterogeneous prime-power expansion terms")
    print(f"{layouts} true projected layouts, {rows} target budgets and {added} new actual conflicts")
