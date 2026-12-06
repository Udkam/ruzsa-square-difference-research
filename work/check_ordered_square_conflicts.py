"""Exact dyadic and CRT checks for ordered modular-square conflicts."""

from collections import Counter, defaultdict
from itertools import combinations, product
from math import gcd, isqrt, prod

from check_stable_thin_wing_square_cuts import exact_intervals


def dyadic_pairs(points, width):
    child_width = 1
    while child_width < width:
        children = defaultdict(lambda: ([], []))
        for x in points:
            block, side = divmod(x // child_width, 2)
            children[block][side].append(x)
        for left, right in children.values():
            if left and right:
                yield left, right
        child_width *= 2


def check_ordered(points, width, primes):
    points = sorted(points)
    assert points and 0 <= points[0] and points[-1] < width
    diffs = Counter(y - x for x, y in combinations(points, 2))
    assert all(isqrt(d) ** 2 != d for d in diffs)
    dyadic = list(dyadic_pairs(points, width))
    assert diffs == Counter(y - x for left, right in dyadic for x, y in product(left, right))

    chars = {}
    for p in primes:
        residues = {x * x % p for x in range(1, p)}
        chars[p] = tuple(0 if a == 0 else 1 if a in residues else -1 for a in range(p))
    count = sum(
        multiplicity for d, multiplicity in diffs.items()
        if all(chars[p][d % p] == 1 for p in primes)
    )
    for p in primes:
        for exponent in (2, 3):
            q = p ** exponent
            residues = {x * x % q for x in range(q) if gcd(x, p) == 1}
            for d in diffs:
                assert (chars[p][d % p] == 1) == (d % q in residues)

    expanded = blocks = 0
    for choices in product((0, 1, 2), repeat=len(primes)):
        character_primes = [p for p, c in zip(primes, choices) if c == 1]
        delta_primes = [p for p, c in zip(primes, choices) if c == 2]
        q = prod(character_primes + delta_primes)
        norm_squared = prod(character_primes)
        sign = (-1) ** len(delta_primes)
        kernel = [
            prod(chars[p][d % p] for p in character_primes)
            * int(all(d % p == 0 for p in delta_primes)) for d in range(q)
        ]
        total = 0
        for left, right in dyadic:
            u, v = (Counter(x % q for x in side) for side in (left, right))
            value = sum(a * b * kernel[(j - i) % q] for (i, a), (j, b) in product(u.items(), v.items()))
            assert value ** 2 <= norm_squared * sum(a * a for a in u.values()) * sum(b * b for b in v.values())
            total += value
            blocks += 1
        assert total == sum(multiplicity * kernel[d % q] for d, multiplicity in diffs.items())
        expanded += sign * total
    assert (1 << len(primes)) * count == expanded
    return blocks, count


def check_common_factor_step(points, moduli, primes):
    assigned = {x: moduli[i % len(moduli)] for i, x in enumerate(sorted(points))}
    divisors = {m: {p for p in primes if m % p == 0} for m in moduli}
    max_factors = max(map(len, divisors.values()))
    checks = active = 0
    for count in range(len(primes) + 1):
        for common in map(set, combinations(primes, count)):
            eligible = [x for x, m in assigned.items() if common <= divisors[m]]
            missed = defaultdict(set)
            for x, y in combinations(eligible, 2):
                d = y - x
                if any(d % p == 0 or pow(d % p, (p - 1) // 2, p) != 1 for p in common):
                    continue
                m, n = assigned[x], assigned[y]
                g = gcd(m, n)
                same_row = m == n and x % m == y % n
                counted = not same_row and any(root * root % g == d % g for root in range(g))
                if not counted:
                    assert (divisors[m] & divisors[n]) - common
                    missed[x].add(y)
                    missed[y].add(x)
            checks += 1
            if missed:
                anchor = max(missed, key=lambda x: len(missed[x]))
                choices = [
                    sum(p in divisors[assigned[y]] for y in missed[anchor])
                    for p in divisors[assigned[anchor]] - common
                ]
                assert max(choices) * max_factors * len(eligible) >= sum(map(len, missed.values()))
                active += 1
    return checks, active


if __name__ == "__main__":
    _, hosts = exact_intervals(67)
    cases = checks = selection_checks = active_selections = 0
    for width in range(15, 68):
        for primes in ((3,), (5,), (7,), (3, 5), (3, 7)):
            count, _ = check_ordered(hosts[width], width, primes)
            cases += 1
            checks += count
        for moduli in ((9, 25, 49), (15, 21, 35), (9, 45, 63), (9, 15, 45)):
            count, active = check_common_factor_step(hosts[width], moduli, (3, 5, 7))
            selection_checks += count
            active_selections += active
    for n, period, primes in product((16, 23, 35), (3, 5), ((3, 5), (3, 7), (5, 7), (3, 5, 7))):
        width = n * period * period
        lift = {period * (u + period * a) for a in hosts[n] for u in range(period)}
        for points in (lift, set(sorted(lift)[::2])):
            count, _ = check_ordered(points, max(width, prod(primes) ** 2), primes)
            cases += 1
            checks += count
    print(f"{cases} genuine ordered difference tables; {checks} exact dyadic bilinear bounds")
    print("Every unit-square CRT expansion matches direct counting and prime-power lifts.")
    print(f"{selection_checks} extra-prime selection checks, including {active_selections} nonempty obstructions")
