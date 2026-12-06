"""Check the cross-type smooth projection on ordered integer pairs."""

from collections import Counter, defaultdict
from functools import cache
from itertools import combinations, product
from math import gcd, isqrt, prod

from check_mixed_modular_occupancy import squarefree_part
from check_ordered_square_conflicts import dyadic_pairs
from check_stable_thin_wing_square_cuts import exact_intervals


@cache
def squares_mod(modulus):
    return {x * x % modulus for x in range(modulus)}


def is_square_mod(value, modulus):
    return value % modulus in squares_mod(modulus)


def small_type(point, period, rough_primes):
    small = period
    for prime in rough_primes:
        while small % prime == 0:
            small //= prime
    return small, point % small


def by_type(side, types):
    groups = defaultdict(list)
    for point in side:
        groups[types[point]].append(point)
    return groups


def character_term(left, right, chars, deltas):
    modulus = prod(chars + deltas)
    kernel = [
        prod(0 if d % p == 0 else 1 if is_square_mod(d, p) else -1 for p in chars)
        * int(all(d % p == 0 for p in deltas))
        for d in range(modulus)
    ]
    lhs, rhs = (Counter(x % modulus for x in side) for side in (left, right))
    value = sum(a * b * kernel[(y - x) % modulus] for (x, a), (y, b) in product(lhs.items(), rhs.items()))
    assert value ** 2 <= prod(chars) * sum(a * a for a in lhs.values()) * sum(b * b for b in rhs.values())
    return (-1) ** len(deltas) * value, modulus, lhs, rhs


def rough_check(left, right, common, prime_sets, periods, width, capacities, types):
    pairs = list(product(left, right))
    count = sum(
        all((y - x) % p and is_square_mod(y - x, p) for p in common)
        for x, y in pairs
    )
    expansion = 0
    occupancy_checks = 0
    for term in product((0, 1, 2), repeat=len(common)):
        chars = [p for p, kind in zip(common, term) if kind == 1]
        deltas = [p for p, kind in zip(common, term) if kind == 2]
        contribution, modulus, lhs, rhs = character_term(left, right, chars, deltas)
        expansion += contribution
        if modulus == 1:
            continue
        for side, occupancy in zip((left, right), (lhs, rhs)):
            small, _ = types[side[0]]
            free = squarefree_part(small)
            pitch = small * free * modulus ** 2
            assert all(periods[x] * squarefree_part(periods[x]) % pitch == 0 for x in side)
            span = (width + pitch - 1) // pitch
            if span < len(capacities):
                assert max(occupancy.values()) <= free * modulus * capacities[span]
                occupancy_checks += 1
    assert (1 << len(common)) * count == expansion

    missed = [
        (x, y) for x, y in pairs
        if all((y - x) % p and is_square_mod(y - x, p) for p in common)
        and not is_square_mod(y - x, gcd(periods[x], periods[y]))
    ]
    if not missed:
        return occupancy_checks, False
    fixed = set(common)
    assert all((prime_sets[x] & prime_sets[y]) - fixed for x, y in missed)
    left_counts = Counter(p for x in left for p in prime_sets[x] - fixed)
    right_counts = Counter(p for y in right for p in prime_sets[y] - fixed)
    k = max(len(prime_sets[x]) for x in left + right)
    assert sum(left_counts[p] * right_counts[p] for p in left_counts) >= len(missed)
    assert any(
        4 * k * len(right) * left_counts[p] >= len(missed)
        and 4 * k * len(left) * right_counts[p] >= len(missed)
        for p in left_counts.keys() & right_counts.keys()
    )
    return occupancy_checks, True


def varying_prime_check(left, right, prime_sets, periods):
    shared = sorted(set.union(*(prime_sets[x] for x in left)) & set.union(*(prime_sets[y] for y in right)))
    weighted = full_conflicts = 0
    possible_counts = set()
    for x, y in product(left, right):
        common = prime_sets[x] & prime_sets[y]
        possible_counts.add(len(common))
        if all((y - x) % p and is_square_mod(y - x, p) for p in common):
            weighted += 1 << len(common)
            assert is_square_mod(y - x, gcd(periods[x], periods[y]))
        full_conflicts += is_square_mod(y - x, gcd(periods[x], periods[y]))
    maximum = max(possible_counts)
    assert weighted <= (1 << maximum) * full_conflicts

    expanded = len(left) * len(right)
    terms = 0
    for choices in product((0, 1, 2), repeat=len(shared)):
        chars = [p for p, kind in zip(shared, choices) if kind == 1]
        deltas = [p for p, kind in zip(shared, choices) if kind == 2]
        selected = set(chars + deltas)
        if not selected:
            continue
        left_active = [x for x in left if selected <= prime_sets[x]]
        right_active = [y for y in right if selected <= prime_sets[y]]
        if left_active and right_active:
            value, _, _, _ = character_term(left_active, right_active, chars, deltas)
            expanded += value
            terms += 1
    assert expanded == weighted
    return terms, len(possible_counts) > 1


def check_projection(points, width, periods, rough_primes, capacities):
    types = {x: small_type(x, periods[x], rough_primes) for x in points}
    prime_sets = {x: {p for p in rough_primes if periods[x] % p == 0} for x in points}
    nodes = list(dyadic_pairs(sorted(points), width))
    actual = {
        (x, y) for x, y in combinations(sorted(points), 2)
        if types[x] != types[y] and is_square_mod(y - x, gcd(types[x][0], types[y][0]))
    }
    found = set()
    rectangles = crt_checks = occupancies = active = varying_terms = varying_rectangles = 0
    assert all(periods[x] * squarefree_part(periods[x]) <= width for x in points)
    for left, right in nodes:
        for (g, left_type), (h, right_type) in product(by_type(left, types).items(), by_type(right, types).items()):
            if g == h or not is_square_mod(h[1] - g[1], gcd(g[0], h[0])):
                continue
            rectangles += 1
            pairs = set(product(left_type, right_type))
            assert not (pairs & found)
            found.update(pairs)
            terms, heterogeneous = varying_prime_check(left_type, right_type, prime_sets, periods)
            varying_terms += terms
            varying_rectangles += heterogeneous
            common = set.intersection(*(prime_sets[x] for x in left_type + right_type))
            for size in range(len(common) + 1):
                for chosen in combinations(sorted(common), size):
                    checks, nonempty = rough_check(
                        left_type, right_type, chosen, prime_sets, periods, width, capacities, types
                    )
                    occupancies += checks
                    crt_checks += 1
                    active += nonempty
    assert found == actual
    return rectangles, crt_checks, occupancies, active, varying_terms, varying_rectangles


def check_obstruction(seed, length, small, prime):
    modulus = small * prime ** 2
    width = 2 * modulus * length
    rows = []
    left_rows = prime // 2
    for i in range(prime):
        side = int(i >= left_rows)
        digit = prime * i + prime ** 2 * (((side - prime * i) * pow(prime ** 2, -1, small)) % small)
        assert digit % small == side and digit % (prime ** 2) == prime * i
        row = {side * modulus * length + digit + modulus * a for a in seed}
        assert all(0 <= x < width for x in row)
        rows.append(row)
    labels = sorted((point, i) for i, row in enumerate(rows) for point in row)
    assert len({x for x, _ in labels}) == prime * len(seed)
    projected = 0
    for (x, i), (y, j) in combinations(labels, 2):
        difference = y - x
        assert isqrt(difference) ** 2 != difference
        if i != j:
            assert difference % prime == 0 and difference % (prime ** 2) != 0
            assert not is_square_mod(difference, modulus)
        if i < left_rows <= j:
            assert difference % small == 1
            projected += 1
    assert projected == left_rows * (prime - left_rows) * len(seed) ** 2
    return projected


if __name__ == "__main__":
    capacities, hosts = exact_intervals(57)
    rectangles = crt_checks = occupancies = active = varying_terms = varying_rectangles = 0
    for size, layout in product((16, 21, 27, 35, 44, 53), range(8)):
        points = sorted({36 * a + r for a in hosts[size] for r in (0, 10)})
        width = 36 * size
        pool = (
            (1, 2, 4, 6, 10, 12, 18, 20),
            (3, 6, 12, 15, 30, 36, 60),
            (3, 9, 15, 18, 27, 30, 45),
        )[layout % 3]
        pool = [m for m in pool if m * squarefree_part(m) <= width]
        periods = {x: pool[(index + layout // 3) % len(pool)] for index, x in enumerate(points)}
        r, c, o, a, terms, heterogeneous = check_projection(points, width, periods, (3, 5, 7), capacities)
        rectangles += r
        crt_checks += c
        occupancies += o
        active += a
        varying_terms += terms
        varying_rectangles += heterogeneous
    examples = 0
    projected = 0
    for size, smooth, prime in product((8, 17, 24), (4, 16, 64), (3, 5, 7, 11)):
        projected += check_obstruction(hosts[size], size, smooth, prime)
        examples += 1
    print(f"{rectangles} exact ordered cross-type rectangles, {crt_checks} CRT expansions")
    print(f"{occupancies} square-fibre occupancy bounds, {active} nonempty common-prime selections")
    print(f"{varying_terms} pair-dependent CRT terms, {varying_rectangles} rectangles with varying common-prime counts")
    print(f"{examples} real CRT obstructions with zero mixed conflicts and {projected} projected conflicts")
