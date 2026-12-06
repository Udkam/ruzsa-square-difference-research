"""Exact scaled optimisation of ordered hull renewal certificates on true hosts."""

from collections import defaultdict
from functools import cache
from itertools import combinations
from math import gcd

from check_first_square_capacity_increment import clique_search
from check_ordered_variable_period_renewal import squarefree_kernel
from check_record_middle_digit_roots import capacities_from_ends, points


SCALE = 10**6


@cache
def modular_squares(modulus):
    return frozenset(x * x % modulus for x in range(modulus))


def compatible(left, right):
    m, x, y = left
    n, a, b = right
    divisor = gcd(m, n)
    squares = modular_squares(divisor)
    return (
        (b <= x or (a - x) % divisor not in squares)
        and (y <= a or (x - a) % divisor not in squares)
    )


@cache
def scaled_weight(m, span, length, numerator, denominator):
    kernel = squarefree_kernel(m)
    target = (SCALE * kernel)**denominator * span**numerator
    divisor = (length * m * kernel)**numerator
    low, high = 0, SCALE + 1
    while high - low > 1:
        middle = (low + high) // 2
        if middle**denominator * divisor <= target:
            low = middle
        else:
            high = middle
    assert low**denominator * divisor <= target < high**denominator * divisor
    return low


def weighted_clique(candidates, weights):
    adjacent = [
        sum(1 << j for j, right in enumerate(candidates) if i != j and compatible(left, right))
        for i, left in enumerate(candidates)
    ]
    best = 0

    def color_order(mask):
        prior_total = 0
        while mask:
            available = mask
            max_current = 0
            while available:
                i = available.bit_length() - 1
                bit = 1 << i
                max_current = max(max_current, weights[i])
                yield i, prior_total + max_current
                available = (available ^ bit) & ~adjacent[i]
                mask ^= bit
            prior_total += max_current

    def search(mask, value):
        nonlocal best
        best = max(best, value)
        for i, bound in reversed(list(color_order(mask))):
            if value + bound <= best:
                return
            search(mask & adjacent[i], value + weights[i])
            mask ^= 1 << i

    search((1 << len(candidates)) - 1, 0)
    return best


def modulus_menu(host):
    groups = defaultdict(list)
    for x, y in combinations(host, 2):
        span = y - x
        for modulus in range(2, span + 1):
            if span % modulus == 0:
                groups[modulus].append((modulus, x, y))
    return groups


def certificate_bound(host, length, numerator, denominator, varying, rounding, min_step=1):
    grouped = {modulus: menu for modulus, menu in modulus_menu(host).items()
               if modulus * squarefree_kernel(modulus) >= min_step}
    menus = [sum(grouped.values(), [])] if varying else grouped.values()
    best = 0
    for menu in menus:
        items = sorted((scaled_weight(m, y - x, length, numerator, denominator) + rounding,
                        (m, x, y)) for m, x, y in menu)
        weights = [w for w, _ in items]
        candidates = [c for _, c in items]
        best = max(best, weighted_clique(candidates, weights))
    return best


def check_certificate():
    n = 73
    adjacency, cliques, extendable = clique_search(n)
    capacities = capacities_from_ends(n, adjacency, extendable)
    assert all(capacities[n]**5 * u**3 > capacities[u]**5 * n**3 for u in range(1, n))
    assert capacities[n] == 20
    hosts = [points(mask) for mask in cliques((1 << n) - 1, capacities[n])]
    assert len(hosts) == 12
    return n, hosts


if __name__ == "__main__":
    n, hosts = check_certificate()
    witness_host = (0, 2, 5, 7, 10, 15, 20, 22, 28, 33, 50, 52, 55, 57, 60, 62, 65, 67, 70, 72)
    witness = ((65, 2, 67), (65, 5, 70), (13, 0, 65), (13, 7, 72))
    assert witness_host in hosts
    assert all(x in witness_host and y in witness_host and (y - x) % m == 0 for m, x, y in witness)
    assert all(compatible(left, right) for left, right in combinations(witness, 2))
    assert min(m * squarefree_kernel(m) for m, _, _ in witness) == 169
    assert sum(scaled_weight(m, y - x, n, 7, 10) for m, x, y in witness) == 1008144

    expected = {
        (3, 5, 1): [1675275, 1675278, 1926320, 1926324],
        (2, 3, 1): [1180863, 1180866, 1247624, 1247628],
        (7, 10, 1): [1020198, 1020200, 1020198, 1020200],
        (7, 10, 26): [991419, 991422, 1008144, 1008148],
        (7, 10, 169): [991419, 991422, 1008144, 1008148],
    }
    for (p, q, step), answer in expected.items():
        bounds = [
            max(certificate_bound(host, n, p, q, variable, rounding, step) for host in hosts)
            for variable, rounding in ((False, 0), (False, 1), (True, 0), (True, 1))
        ]
        assert bounds == answer
        print(f"{p}/{q}, square step at least {step}: common/variable scaled bounds {bounds}")
