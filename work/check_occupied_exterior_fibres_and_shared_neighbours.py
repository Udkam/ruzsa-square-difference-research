"""Exact checks of occupied-fibre evasion, root columns, and phase counts."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import isqrt, prod

from check_cut_information_exact_exchanges import check_record, optimal_hosts
from check_stable_thin_wing_square_cuts import exact_intervals


def square_free(points):
    return all(isqrt(y - x) ** 2 != y - x for x, y in combinations(sorted(points), 2))


def old_neighbours(old, new):
    return {x for x in old if any(isqrt(y - x) ** 2 == y - x for y in new)}


def check_two_fibres(capacity, hosts):
    old = hosts[23]
    assert check_record(capacity, 23, 2) and len(old) == 10
    groups = []
    for residue, low, high in ((0, 46, 90), (2, 92, 136)):
        sites = tuple(y for y in range(low, high) if y % 4 == residue)
        extremizers = optimal_hosts(len(sites), capacity[len(sites)])
        groups.append([frozenset(sites[i] for i in seed) for seed in extremizers])
    checks = 0
    for left, right in product(*groups):
        assert len(left) == len(right) == 5 and square_free(left | right)
        ln, rn = old_neighbours(old, left), old_neighbours(old, right)
        assert ln and rn and not ln & rn
        checks += 1
    return checks


def check_marker_columns(old):
    n, h, v, q = 10 ** 12, 10 ** 9, 4, 37
    low, high = 2 * n, 2 * n + h
    marker_seed = (0, 2, 5, 8)
    period = v * q * q
    root_step = v * q
    quotient_width = (h + period - 1) // period
    root_tests = multi_root = alternative_shifts = 0
    for x in sorted(old):
        first_root, last_root = isqrt(low - x - 1) + 1, isqrt(high - x - 1)
        for residue in range(root_step):
            if residue % q == 0 or (x + residue ** 2) % v:
                continue
            roots = range(first_root + (residue - first_root) % root_step, last_root + 1, root_step)
            hits = [x + root ** 2 for root in roots]
            assert len({y % period for y in hits}) == len(hits)
            assert len({y % root_step for y in hits}) <= 1
            multi_root += len(hits) > 1
            occupied = set()
            for y in hits:
                first = low + (y - low) % period
                local = (y - first) // period
                options = {local - u for u in marker_seed}
                assert len(options) == 4 and all(1 - quotient_width <= t < quotient_width for t in options)
                # Select a different shift in each square-step column, ensuring
                # the indicated real root endpoint is occupied.
                shift = min(options)
                occupied.update(first + period * (u + shift) for u in marker_seed
                                if low <= first + period * (u + shift) < high)
                root_tests += 1
                alternative_shifts += len(options)
            assert set(hits) <= occupied and square_free(occupied)
    assert multi_root > 0
    return root_tests, alternative_shifts, multi_root


def check_phase_moments(old):
    core = max(({x for x in old if x % 5 == r} for r in range(5)), key=len)
    total = 0
    for primes in ((7,), (11,), (7, 11)):
        modulus = prod(primes)
        unit_squares = {p: {a * a % p for a in range(1, p)} for p in primes}
        counts = Counter()
        for c in range(modulus):
            counts[c] = sum(all((c - x) % p in unit_squares[p] for p in primes) for x in core)
        density = prod(Fraction(p - 1, 2 * p) for p in primes)
        assert Fraction(sum(counts.values()), modulus) == density * len(core)
        simultaneous = 0
        for x, y in product(core, repeat=2):
            simultaneous += prod(len({(x + a) % p for a in unit_squares[p]}
                                     & {(y + a) % p for a in unit_squares[p]}) for p in primes)
        assert sum(count * count for count in counts.values()) == simultaneous
        total += modulus
    return total


if __name__ == "__main__":
    sizes, hosts = exact_intervals(23)
    paired = check_two_fibres(sizes, hosts)
    roots, shifts, multi = check_marker_columns(hosts[23])
    phases = check_phase_moments(hosts[23])
    print(f"{paired} pairs of exact occupied external-fibre extrema with nonempty disjoint old neighbourhoods.")
    print(f"{roots} real root endpoints, {shifts} exact shifts, and {multi} unshared multi-root column instances.")
    print(f"{phases} exact modular phase counts and three first/second-moment identities.")
