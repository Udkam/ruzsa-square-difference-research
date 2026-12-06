from collections import Counter
from fractions import Fraction
from math import isqrt
from random import Random

from check_prime_square_fibre_guards import (
    exact_hosts,
    independent_subsets,
    is_square_gap,
    matching_size,
)


def exterior_graph(n, width, old):
    guards = {y: set() for y in range(n, n + width)}
    for a in old:
        first = 1 + isqrt(n - a - 1)
        last = isqrt(n + width - 1 - a)
        for r in range(first, last + 1):
            guards[a + r * r].add(a)
    return guards


def weighted_load(guards, capacity):
    return {y: sum((Fraction(1, capacity[a]) for a in adjacent), Fraction())
            for y, adjacent in guards.items()}


def check_rank(guards, weights, menu, q, high=None):
    if high is None:
        high = {y for y in menu if weights[y] >= q}
    low = set(menu) - high
    rank_low = matching_size(sorted(low), guards)
    rank = matching_size(sorted(menu), guards)
    assert len(high) + rank_low - int(rank_low / q) <= rank <= len(high) + rank_low
    mass = Fraction()
    allowance = 0
    for weight in sorted(weights[y] for y in high):
        mass += weight
        if mass > rank_low:
            break
        allowance += 1
    assert len(high) + rank_low - allowance <= rank
    return rank, rank_low


def check_case(n, width, old, menus, primes, thresholds):
    guards = exterior_graph(n, width, old)
    incident = Counter(a for neighbours in guards.values() for a in neighbours)
    weights = weighted_load(guards, incident)
    assert sum(weights.values()) == len(incident)
    clipped = {}
    for p in primes:
        filtered = {y: {a for a in adjacent if (y - a) % (p * p)}
                    for y, adjacent in guards.items()}
        w_p = weighted_load(filtered, incident)
        loss = max(weights[y] - w_p[y] for y in guards)
        if width ** 2 >= 16 * (n + width):
            assert len(incident) == len(old)
            assert loss <= Fraction(4 * (n + width), p * width)
        clipped[p] = (filtered, w_p, loss)

    tests = 0
    nontrivial = 0
    for menu in menus:
        for q in thresholds:
            rank, low_rank = check_rank(guards, weights, menu, q)
            high = {y for y in menu if weights[y] >= q}
            nontrivial += bool(high)
            tests += 1
            for filtered, w_p, loss in clipped.values():
                if q < 2 or loss > q / 2:
                    continue
                trimmed, trimmed_low = check_rank(filtered, w_p, menu, q / 2, high)
                residual = abs((rank - trimmed) - (low_rank - trimmed_low))
                assert residual <= 2 * Fraction(len(menu) - len(high), q)
                tests += 1
    return tests, nontrivial


def allowed_digits(x):
    while x:
        if x % 5 not in (0, 2):
            return False
        x //= 25
    return True


if __name__ == "__main__":
    thresholds = tuple(map(Fraction, ("3/2", "2", "5/2", "3")))
    totals = [0, 0]
    for n in range(6, 37):
        _, hosts = exact_hosts(n, limit=3)
        for old in hosts:
            for width in (5, 9):
                menus = [tuple(n + y for y in menu) for menu in independent_subsets(width)]
                checks = check_case(n, width, old, menus, (3, 5, 7), thresholds)
                totals = [left + right for left, right in zip(totals, checks)]

    n, width = 250_000, 2_600
    old = tuple(x for x in range(n) if allowed_digits(x))
    seed = [y for y in range(width - 128) if allowed_digits(y)]
    rng = Random(117)
    menus = [tuple(n + start + x for x in rng.sample(seed, 70))
             for start in range(0, 128, 8)]
    for menu in menus:
        assert all(not is_square_gap(abs(y - z)) for y in menu for z in menu)
    checks = check_case(n, width, old, menus, (17, 23, 31, 47, 59), thresholds)
    totals = [left + right for left, right in zip(totals, checks)]
    assert totals[1] > 0
    print(f"Exact rank and weighted prime comparison checks: {totals[0]}")
    print(f"Original-graph tests with nonempty high-weight part: {totals[1]}")
