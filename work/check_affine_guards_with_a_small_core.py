"""Verify shifted unit-square counts and small-core compression on true inputs."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import islice, product
from math import gcd, isqrt

from check_first_square_capacity_increment import clique_search
from check_record_middle_digit_roots import capacities_from_ends, points


def capacity_on_residue(host, step, length, capacities):
    count = Counter(point % step for point in host)
    bound = step * capacities[(length + step * step - 1) // (step * step)]
    assert max(count.values(), default=0) <= bound


def unit_squares(modulus):
    return {r * r % modulus for r in range(modulus) if gcd(r, modulus) == 1}


def check_shifted_rectangle(left, right, prime, length, capacities):
    capacity_on_residue(left, prime, length, capacities)
    capacity_on_residue(right, prime, length, capacities)
    square_set = unit_squares(prime)
    mean = Fraction(prime - 1, 2 * prime) * len(left) * len(right)
    if isqrt(prime) == 1:
        spectral_bound = Fraction(2)
    else:
        spectral_bound = Fraction(1, isqrt(prime) - 1)
    width_cap = capacities[(length + prime * prime - 1) // (prime * prime)]
    error_sq = Fraction(prime - 1, 2 * prime) ** 2 * spectral_bound ** 2 * prime ** 4 * width_cap ** 2
    error_sq *= len(left) * len(right)
    checked = 0
    for first, second, shift in product(range(1, prime), range(1, prime), range(prime)):
        pairs = sum((first * a - second * b + shift) % prime in square_set for a in left for b in right)
        assert (pairs - mean) ** 2 <= error_sq
        checked += 1
    return checked


def check_core_pairs(low, high, core, tail, stride):
    complete = core * tail ** 3
    local_squares = {r * r % complete for r in range(complete)}
    tail_squares = unit_squares(tail)
    tags = defaultdict(list)
    for b, a in product(high, low):
        tags[(a + stride * b) % core].append((a, b))
    witnessed = genuine_integer_edges = 0
    for records in tags.values():
        for a, b in records:
            for aa, bb in records:
                if not (bb > b and aa != a):
                    continue
                gap = aa - a + stride * (bb - b)
                residue = gap * pow(core, -1, tail) % tail
                if residue not in tail_squares:
                    continue
                assert gap > 0 and gap % core == 0 and gap % complete in local_squares
                witnessed += 1
                genuine_integer_edges += isqrt(gap) ** 2 == gap
    return witnessed, genuine_integer_edges


if __name__ == "__main__":
    adjacency, cliques, extendable = clique_search(97)
    capacities = capacities_from_ends(97, adjacency, extendable)
    tests = 0
    for length in (25, 35, 48, 63, 91, 97):
        exact = [points(mask) for mask in islice(cliques((1 << length) - 1, capacities[length]), 2)]
        for left, right in product(exact, repeat=2):
            for prime in (3, 5, 7):
                if prime * prime <= length:
                    tests += check_shifted_rectangle(left, right, prime, length, capacities)

    witnesses = actual = 0
    high = points(next(cliques((1 << 13) - 1, capacities[13])))
    for length in (40, 48, 63, 73):
        low = points(next(cliques((1 << length) - 1, capacities[length])))
        stride = (isqrt(length - 1) + 1) ** 2
        local, physical = check_core_pairs(low, high, 4, 3, stride)
        witnesses += local
        actual += physical
    assert witnesses > actual > 0
    print("Shifted unit-square tests, mixed core matches, true integer edges", tests, witnesses, actual)
