"""Check exact congruence budgets and asymmetric matching capacities."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import comb, gcd, isqrt, prod

from check_root_sign_filtered_fibres import phase_occurrences
from check_rough_squareclasses import divisors, factor
from check_stable_thin_wing_square_cuts import exact_intervals, maximum_matching
from check_truncated_divisor_energy import primitive_energies


def square_completion(q):
    return prod(prime for prime, exponent in factor(q) if exponent % 2)


def exponent_one_primes(q):
    return tuple(prime for prime, exponent in factor(q) if exponent == 1)


def check_occupancy(hosts, capacity):
    checks = 0
    for width, q in product(range(1, len(hosts)), range(1, 85)):
        seed = hosts[width]
        residues = Counter(x % q for x in seed)
        completion = square_completion(q)
        modulus = q * completion
        assert isqrt(modulus) ** 2 == modulus
        assert all(isqrt(q * s) ** 2 != q * s for s in range(1, completion))
        true_cap = capacity[(width + modulus - 1) // modulus]
        assert max(residues.values()) <= completion * true_cap
        assert sum(size * size for size in residues.values()) <= (
            len(seed) * completion * true_cap
        )
        checks += 1
    return checks


def integer_log(base, height):
    value, exponent = 1, 0
    while value * base <= height:
        value *= base
        exponent += 1
    return exponent


def check_denominator_sectors(points, width, cutoff, energies):
    checks = split_checks = 0
    differences = Counter(y - x for x, y in combinations(sorted(points), 2))
    ones = {q: exponent_one_primes(q) for q in range(1, cutoff + 1)}
    for y, high, limit in ((2, 5, 0), (2, 7, 1), (3, 13, 2), (5, 11, 0)):
        family = {
            q for q, primes in ones.items()
            if sum(y < prime <= high for prime in primes) <= limit
        }
        cores = {q for q, primes in ones.items() if all(prime <= y for prime in primes)}
        medium_count = integer_log(y, width)
        high_count = integer_log(high, width)
        multiplicity = 2 ** high_count * sum(
            comb(medium_count, count) for count in range(min(medium_count, limit) + 1)
        )
        sector_pairs = core_pairs = 0
        for difference, count in differences.items():
            all_divisors = set(divisors(difference))
            eligible = family & all_divisors
            core_divisors = cores & all_divisors
            split = set()
            for q in eligible:
                medium = prod(prime for prime in ones[q] if y < prime <= high)
                large = prod(prime for prime in ones[q] if prime > high)
                core = q // (medium * large)
                assert core in core_divisors and gcd(core, medium * large) == 1
                split.add((core, medium, large))
                split_checks += 1
            assert len(split) == len(eligible)
            assert len(eligible) <= multiplicity * len(core_divisors)
            sector_pairs += len(eligible) * count
            core_pairs += len(core_divisors) * count
        reduced_sum = sum(Fraction(energies[q], q) for q in family)
        assert reduced_sum <= len(family) * len(points) + 2 * sector_pairs
        assert reduced_sum <= cutoff * len(points) + 2 * multiplicity * core_pairs
        checks += 1
    return checks, split_checks


def check_square_substrates(lower, upper, p, width, d_lower, d_upper, capacity, primes):
    assert all((x - y) % (p * p) == 0 for x, y in product(lower, upper))
    assert all(isqrt(y - x) ** 2 != y - x
               for x, y in combinations(sorted(lower | upper), 2))
    gap = min(upper) - max(lower)
    assert gap >= 4 * width
    base_cap = capacity[(width + p * p - 1) // (p * p)]
    steps = {lower: (p * d_lower) ** 2, upper: (p * d_upper) ** 2}
    caps = {side: capacity[(width + step - 1) // step] for side, step in steps.items()}
    edge_count = load = sub_matches = full_matches = witnesses = 0
    common = Counter()
    for entries in phase_occurrences(lower, upper, p, width).values():
        groups = defaultdict(list)
        full = defaultdict(set)
        for a, b, root in entries:
            full[a].add(b)
            if all(root % prime for prime in primes):
                signs = tuple(2 * (root % prime) < prime for prime in primes)
                groups[root % (p * p), signs].append((a, b))
        assert len(groups) <= 2 ** (1 + len(primes))
        full_matches += len(maximum_matching(full))
        for entries_in_group in groups.values():
            left_targets, right_sources = defaultdict(set), defaultdict(set)
            for a, b in entries_in_group:
                left_targets[a].add(b)
                right_sources[b].add(a)
            sub_matches += len(maximum_matching(left_targets))
            edge_count += len(entries_in_group)
            load += sum(len(left_targets[a]) + len(right_sources[b]) - 1
                        for a, b in entries_in_group)
            for neighbours in (*left_targets.values(), *right_sources.values()):
                common.update(combinations(sorted(neighbours), 2))
    r_low = 2 * isqrt(gap - 2 * width)
    r_high = 2 * isqrt(max(upper))
    split_budget = plain_budget = 0
    for side, other in ((lower, upper), (upper, lower)):
        step = steps[side]
        d_squared = step // (p * p)
        for x, y in combinations(sorted(side), 2):
            quotient, remainder = divmod(y - x, step)
            assert remainder == 0
            band = {e for e in divisors(d_squared * quotient) if r_low <= e <= r_high}
            pairs = {(gcd(e, d_squared), e // gcd(e, d_squared)) for e in band}
            assert len(pairs) == len(band)
            assert all(t in divisors(d_squared) and k in divisors(quotient) and
                       r_low <= t * k <= r_high for t, k in pairs)
            weight = sum(all(e % prime for prime in primes) for e in band)
            assert common[x, y] <= caps[other] * weight
            split_budget += caps[other] * weight
            plain_budget += base_cap * weight
            witnesses += common[x, y]
    assert load == edge_count + 2 * witnesses
    assert load <= edge_count + 2 * split_budget
    assert sub_matches * load >= edge_count ** 2
    assert 2 ** (1 + len(primes)) * full_matches >= sub_matches
    return edge_count, witnesses, split_budget, plain_budget


if __name__ == "__main__":
    capacity, hosts = exact_intervals(64)
    occupancy = check_occupancy(hosts, capacity)
    sectors = splits = cases = strict = nonempty = 0
    for n, dilation, carrier in product((15, 22, 39, 58, 64), (1, 5, 7), (1, 2)):
        points = sorted(dilation ** 2 * x for x in hosts[n])[::carrier]
        width = dilation ** 2 * n
        cutoff = min(width, 100)
        totals = check_denominator_sectors(points, width, cutoff, primitive_energies(points, cutoff))
        sectors += totals[0]
        splits += totals[1]
    for n, d_lower, d_upper, p, width, offset in product(
        (12, 21, 28), (1, 2, 4), (1, 3), (3, 7), (7, 19, 48, 133), (72, 79, 88)
    ):
        k = max(2, len(hosts[n]) // 3)
        sorted_seed = sorted(hosts[n])
        lower = frozenset((p * d_lower) ** 2 * x for x in sorted_seed[:k])
        start = max(lower) + p * p * offset
        upper = frozenset(start + (p * d_upper) ** 2 * x for x in sorted_seed[-k:])
        if min(upper) - max(lower) < 4 * width or any(
            isqrt(y - x) ** 2 == y - x for x, y in product(lower, upper)
        ):
            continue
        for primes in ((), (5,), (5, 11)):
            edges, _, budget, baseline = check_square_substrates(
                lower, upper, p, width, d_lower, d_upper, capacity, primes
            )
            nonempty += edges > 0
            strict += budget < baseline
            cases += 1
    # Preserve the original exact two-witness example under real square dilation.
    for dilation in (2, 4):
        physical_scale = dilation ** 2
        lower = frozenset(physical_scale * x for x in (0, 18))
        upper = frozenset(physical_scale * x for x in (171, 450))
        _, witnesses, budget, baseline = check_square_substrates(
            lower, upper, 3, 30 * physical_scale, dilation, dilation, capacity, ()
        )
        assert witnesses >= 2 and budget < baseline
    print(f"{occupancy} exact square-completion class budgets")
    print(f"{sectors} denominator-sector comparisons and {splits} canonical nonzero-difference splits")
    print(f"{cases} asymmetric substrate cases, {nonempty} with real edges, {strict} strictly tighter budgets")
