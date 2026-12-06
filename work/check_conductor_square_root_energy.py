"""Check real affine root counts using integer conductor energies."""

from collections import Counter
from itertools import combinations, product
from math import isqrt, prod

from check_first_square_capacity_increment import clique_search
from check_record_middle_digit_roots import capacities_from_ends, points


def factor(value):
    factors = {}
    for p in range(2, isqrt(value) + 1):
        while value % p == 0:
            value //= p
            factors[p] = factors.get(p, 0) + 1
    if value > 1:
        factors[value] = 1
    return factors


def root_counts(modulus):
    return Counter(r * r % modulus for r in range(modulus))


def divisors_with_primes(primes):
    for size in range(1, len(primes) + 1):
        for subset in combinations(primes, size):
            yield prod(subset), subset


def check_host(host, width):
    differences = Counter(y - x for x in host for y in host)
    checks = p3_checks = paired_p3_checks = 0
    for h in range(1, width):
        h_factors = factor(h)
        v_primes = [p for p, exponent in h_factors.items() if p != 2 and exponent == 1]
        v = prod(v_primes)
        u = h // v
        within = {d: count for d, count in differences.items() if d % u == 0}
        total = sum(within.values())
        roots = root_counts(h)
        subroots = root_counts(v)
        actual = sum(count * roots[d % h] for d, count in differences.items())
        weighted = sum(count * subroots[d % v] for d, count in within.items())
        assert actual >= weighted

        energy_sum = 0
        loss_upper = 0
        for q, subset in divisors_with_primes(v_primes):
            energy = sum(count * prod(p - 1 if d % p == 0 else -1 for p in subset)
                         for d, count in within.items())
            occupancy_bound = q * sum(count for d, count in within.items() if d % q == 0)
            assert 0 <= energy <= occupancy_bound
            energy_sum += energy
            if sum(p % 4 == 3 for p in subset) % 2 == 0:
                loss_upper += energy // isqrt(q) + bool(energy % isqrt(q))

        assert total + energy_sum == v * sum(count for d, count in within.items() if d % v == 0)
        assert weighted >= total - loss_upper
        if 2 * loss_upper <= total:
            checks += 1
            count_p3 = sum(p % 4 == 3 for p in v_primes)
            p3_checks += count_p3 >= 1
            paired_p3_checks += count_p3 >= 2
    return checks, p3_checks, paired_p3_checks


def has_square_gap(values):
    return any(isqrt(y - x) ** 2 == y - x for x, y in combinations(sorted(values), 2))


def check_semiprime_planting(cliques, capacities):
    modulus = 13
    stride = (15 * modulus) ** 2
    width = 16 * stride * 12
    residue = next(r for r in range(1, 15 * modulus) if r % (3 * modulus) == 1 and r % 5 == 4)
    offset = 3 * residue
    seed = points(next(cliques((1 << 12) - 1, capacities[12])))
    digits = (0, 2, 5, 7, 10, 12, 15, 17, 20, 22)
    old = {a + 25 * b + 625 * c for a, b, c in product(digits, repeat=3)}
    assert not has_square_gap(old)

    squares = {r * r % modulus for r in range(modulus)}
    signed_squares = squares | {-r % modulus for r in squares}
    safe = [{x for x in old if (x - a) % modulus not in signed_squares
             and (x - a - offset) % modulus not in signed_squares} for a in range(modulus)]
    phase = max(range(modulus), key=lambda a: len(safe[a]))
    assert safe[phase]
    left = {phase + stride * x for x in seed}

    def good_gap(difference):
        assert difference % 3 == 0 and difference % 5 == 2
        assert width <= 4 * difference <= 3 * width
        q = difference // 3
        return q % 4 == 3 and factor(q) == {q: 1}

    shift_menu = range((width + 3 * stride - 1) // (3 * stride), width // (2 * stride) + 1)
    right_options = [{phase + offset + stride * (t + x) for x in seed} for t in shift_menu]
    counts = [sum(good_gap(y - x) for x in left for y in right) for right in right_options]
    choice = max(range(len(counts)), key=counts.__getitem__)
    right = right_options[choice]
    combined = safe[phase] | left | right
    assert len(combined) == len(safe[phase]) + len(left) + len(right)
    assert min(combined) >= 0 and max(combined) < width and not has_square_gap(combined)
    assert counts[choice] > 0
    return len(shift_menu), len(seed) ** 2 * len(shift_menu), counts[choice]


if __name__ == "__main__":
    limit = 97
    adjacency, cliques, exists = clique_search(limit)
    capacities = capacities_from_ends(limit, adjacency, exists)
    widths = (19, 29, 38, 49, 56, 65, 73, 86, 97)
    results = [check_host(points(next(cliques((1 << n) - 1, capacities[n]))), n) for n in widths]
    counts = tuple(map(sum, zip(*results)))
    assert counts[2] > 0
    print("Exact hosts, tested moduli:", len(widths), sum(n - 1 for n in widths))
    print("Certified half-energy lower bounds, with a 3-mod-4 prime, with at least two:", counts)
    print("Planted shifts, tested cross pairs, semiprime pairs at a best shift:",
          check_semiprime_planting(cliques, capacities))
