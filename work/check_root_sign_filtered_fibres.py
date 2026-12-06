"""Exact checks for root-sign filtering and the remaining divisor weights."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import gcd, isqrt, prod

from check_all_root_occupancy_energy import divisors, energy
from check_stable_thin_wing_square_cuts import exact_intervals, maximum_matching


def phase_occurrences(lower, upper, p, width):
    phases = defaultdict(list)
    for a, b in product(upper, lower):
        gap = a - b
        for r in range(isqrt(gap - 2 * width) + 1, isqrt(gap - width) + 1):
            if r % p:
                phases[gap - r * r].append((a, b, r))
    return phases


def selected_roots(entries, p, primes):
    modulus = prod(primes)
    eligible = [edge for edge in entries if gcd(edge[2], modulus) == 1]
    classes = defaultdict(list)
    for edge in eligible:
        classes[edge[2] % (p * p)].append(edge)
    assert len(classes) <= 2
    if not classes:
        return []
    kept = max(classes.values(), key=len)
    for prime in primes:
        low = [edge for edge in kept if 2 * (edge[2] % prime) < prime]
        high = [edge for edge in kept if 2 * (edge[2] % prime) > prime]
        assert len(low) + len(high) == len(kept)
        kept = max(low, high, key=len)
    assert (1 << (1 + len(primes))) * len(kept) >= len(eligible)
    return kept


def root_groups(entries, p, primes):
    modulus = prod(primes)
    groups = defaultdict(list)
    for edge in entries:
        r = edge[2]
        if gcd(r, modulus) == 1:
            key = (r % (p * p), tuple(2 * (r % q) < q for q in primes))
            groups[key].append(edge)
    assert len(groups) <= 1 << (1 + len(primes))
    return list(groups.values())


def check_case(lower, upper, p, width, small_cap, primes, *, all_colours=False):
    gap = min(upper) - max(lower)
    assert gap >= 4 * width
    phases = phase_occurrences(lower, upper, p, width)
    kept = edge_load = matching_sum = global_sum = 0
    common = Counter()
    modulus = prod(primes)
    for entries in phases.values():
        if all_colours:
            groups = root_groups(entries, p, primes)
            full = defaultdict(set)
            for a, b, _ in entries:
                full[a].add(b)
            global_sum += len(maximum_matching(full))
            assert sum(map(len, groups)) == sum(gcd(r, modulus) == 1 for _, _, r in entries)
        else:
            groups = [selected_roots(entries, p, primes)]
        for selected in groups:
            for (_, _, r), (_, _, s) in combinations(selected, 2):
                assert (r - s) % (p * p) == 0 and gcd(r + s, modulus) == 1
            out, into = defaultdict(set), defaultdict(set)
            for a, b, _ in selected:
                out[a].add(b)
                into[b].add(a)
            for neighbours in (*out.values(), *into.values()):
                common.update(combinations(sorted(neighbours), 2))
            kept += len(selected)
            edge_load += sum(len(out[a]) + len(into[b]) - 1 for a, b, _ in selected)
            matching_sum += len(maximum_matching(out))

    r_low = 2 * isqrt(gap - 2 * width)
    r_high = 2 * isqrt(max(upper))
    xi = 0
    for side in (lower, upper):
        for a, b in combinations(sorted(side), 2):
            weight = sum(
                r_low <= d <= r_high and gcd(d, modulus) == 1
                for d in divisors((b - a) // (p * p))
            )
            assert common[a, b] <= small_cap * weight
            xi += weight
    assert matching_sum * edge_load >= kept * kept
    assert edge_load <= kept + 2 * small_cap * xi
    if all_colours:
        assert global_sum * (1 << (len(primes) + 1)) >= matching_sum
    return kept, xi, sum(common.values())


def check_reduced_weights(points, low, high, modulus):
    allowed = [e for e in range(low, high + 1) if gcd(e, modulus) == 1]
    primitive = {}
    for d in sorted({d for e in allowed for d in divisors(e)}):
        primitive[d] = energy(points, d) - sum(primitive[f] for f in divisors(d) if f != d)
        assert primitive[d] >= 0 and gcd(d, modulus) == 1
    direct = sum(sum((a - b) % e == 0 for e in allowed) for a, b in combinations(points, 2))
    spectral = sum(
        value * sum(Fraction(1, e) for e in allowed if e % d == 0)
        for d, value in primitive.items()
    )
    assert spectral == 2 * direct + len(points) * len(allowed)


def check_prime_costs():
    intervals = 0
    for p, primes, start, width in product(
        (3, 7), ((), (5,), (5, 11), (5, 11, 101, 1009)),
        (1, 37, 1000, 12345), (29, 250, 1000)
    ):
        mod = prod((p, *primes))
        expected = width * prod(Fraction(q - 1, q) for q in (p, *primes))
        actual = sum(gcd(v, mod) == 1 for v in range(start, start + width))
        assert abs(actual - expected) <= 1 << (len(primes) + 1)
        intervals += 1

    source_primes = (5, 7, 11, 13)
    all_divisors = divisors(prod(source_primes) ** 2)
    pure = prod(Fraction(3 * q - 2, q) for q in source_primes)
    costs = 0
    for size in range(1 + len(source_primes)):
        for primes in combinations(source_primes, size):
            residual = sum(
                prod(Fraction(q - 1, q) for q in source_primes if d % q == 0)
                for d in all_divisors if gcd(d, prod(primes)) == 1
            )
            expected = prod(Fraction(3 * q - 2, q) for q in source_primes if q not in primes)
            assert residual == expected
            density = prod(Fraction(q - 1, q) for q in primes)
            assert 4 ** size * residual / density >= pure
            assert 2 ** size * residual / density >= 2 ** len(source_primes)
            costs += 1
    return intervals, costs


if __name__ == "__main__":
    capacities, hosts = exact_intervals(64)
    cases = nonempty = group_nonempty = weight_checks = 0
    for n, p in product(range(20, 65), (3, 7)):
        cells = defaultdict(list)
        for a in sorted(hosts[n]):
            cells[a % (p * p)].append(a)
        for row in cells.values():
            if len(row) < 2:
                continue
            m = len(row) // 2
            lower, upper = set(row[:m]), set(row[-m:])
            gap = min(upper) - max(lower)
            for width in range(1, gap // 4 + 1):
                cap = capacities[(width + p * p - 1) // (p * p)]
                for primes in ((), (5,), (5, 11)):
                    edges, _, _ = check_case(lower, upper, p, width, cap, primes)
                    grouped, _, _ = check_case(lower, upper, p, width, cap, primes, all_colours=True)
                    assert grouped >= edges
                    cases += 1
                    nonempty += edges > 0
                    group_nonempty += grouped > 0

    for n, start, modulus in product(range(16, 65, 3), (2, 4, 8, 12), (1, 5, 35, 55, 105)):
        check_reduced_weights(hosts[n], start, 3 * start, modulus)
        weight_checks += 1

    low, high = {0, 18}, {216, 531}
    assert all(isqrt(a - b) ** 2 != a - b for a, b in combinations(sorted(low | high, reverse=True), 2))
    before = check_case(low, high, 3, 27, capacities[3], ())
    after = check_case(low, high, 3, 27, capacities[3], (5,))
    assert before[1:] == (1, 2) and after[0] > 0 and after[1:] == (0, 0)
    grouped_after = check_case(low, high, 3, 27, capacities[3], (5,), all_colours=True)
    assert grouped_after == (4, 0, 0)
    intervals, costs = check_prime_costs()
    print(f"{cases} exact fibre filter budgets, {nonempty} with retained actual edges")
    print(f"{cases} all-colour joint budgets, {group_nonempty} with retained actual edges")
    print(f"{weight_checks} exact reduced-denominator weight checks")
    print(f"mod-5 sign filter: edge totals {before[0]} -> {after[0]}, common-neighbour count 2 -> 0")
    print(f"{intervals} coprime interval counts and {costs} exact Euler-product cost identities")
