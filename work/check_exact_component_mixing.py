"""Exact finite checks for mixtures of full interval square-graph maximizers."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, islice, product
from math import isqrt
from random import Random

from check_first_square_capacity_increment import clique_search
from check_stable_thin_wing_square_cuts import exact_intervals


def points(mask):
    return frozenset(x for x in range(mask.bit_length()) if mask >> x & 1)


def is_square_edge(x, y):
    distance = abs(x - y)
    return distance > 0 and isqrt(distance) ** 2 == distance


def components(hosts):
    remaining = set().union(*hosts)
    while remaining:
        first = remaining.pop()
        block = {first}
        frontier = [first]
        while frontier:
            x = frontier.pop()
            neighbours = {y for y in remaining if is_square_edge(x, y)}
            remaining.difference_update(neighbours)
            block.update(neighbours)
            frontier.extend(neighbours)
        yield block


def certify_hosts(hosts, width, size):
    for host in hosts:
        assert len(host) == size
        assert all(0 <= x < width for x in host)
        assert all(not is_square_edge(x, y) for x, y in combinations(host, 2))


def options_for_components(hosts):
    for block in components(hosts):
        options = tuple(host & block for host in hosts)
        assert len({len(choice) for choice in options}) == 1
        yield options


def row_counts(host, root):
    return Counter(x % (root * root) for x in host)


def squared_distance(a, b):
    return sum((a[label] - b[label]) ** 2 for label in a.keys() | b.keys())


def energy(counts):
    return sum(value * value for value in counts.values())


def check_mixture(hosts, width, capacities):
    size = capacities[width]
    certify_hosts(hosts, width, size)
    options = tuple(part for part in options_for_components(hosts) if len(set(part)) > 1)
    fixed = frozenset.intersection(*hosts)
    choices = list(product(range(len(hosts)), repeat=len(options)))
    mixtures = {
        choice: fixed.union(*(part[index] for part, index in zip(options, choice)))
        for choice in choices
    }
    certify_hosts(mixtures.values(), width, size)
    edit_checks = 0
    for root in (2, 3, 5, 7):
        cap = capacities[(width + root * root - 1) // (root * root)]
        joint = {choice: row_counts(host, root) for choice, host in mixtures.items()}
        expected = Fraction(sum(energy(counts) for counts in joint.values()), len(choices))
        mean = Counter()
        for host in hosts:
            mean.update(row_counts(host, root))
        variance = 0
        variance_cap = 0
        for part in options:
            rows = [row_counts(local, root) for local in part]
            variance += sum(squared_distance(a, b) for a, b in combinations(rows, 2))
            diam = max(len(a - b) for a, b in combinations(part, 2))
            variance_cap += diam * min(diam, cap)
        assert expected == Fraction(energy(mean) + variance, len(hosts) ** 2)
        assert Fraction(variance, len(hosts) ** 2) <= variance_cap

        observed = {choice: energy(counts) for choice, counts in joint.items()}
        for choice in choices:
            for index, part in enumerate(options):
                for replacement in range(choice[index] + 1, len(hosts)):
                    updated = list(choice)
                    updated[index] = replacement
                    moved = len(part[choice[index]] - part[replacement])
                    assert abs(observed[choice] - observed[tuple(updated)]) <= 2 * cap * moved
                    edit_checks += 1
    return len(choices), edit_checks


def check_deleted_mixtures(hosts, width, size, sampler):
    union = sorted(set().union(*hosts))
    checks = 0
    for amount in (1, 2, 3):
        deleted = set(sampler.sample(union, amount))
        slices = tuple(host - deleted for host in hosts)
        options = [tuple(host & block for host in slices) for block in components(slices)]
        cost = sum(len(host & deleted) for host in hosts)
        for _ in range(4):
            mixed = frozenset().union(*(sampler.choice(part) for part in options))
            assert size - cost <= len(mixed) <= size
            certify_hosts((mixed,), width, len(mixed))
            checks += 1
    return checks


def check_three_way_example(capacities):
    hosts = tuple(map(frozenset, (
        {3, 6, 11, 13, 16, 24, 30, 35, 43, 48, 50, 53, 56, 58, 61, 63},
        {0, 6, 8, 11, 13, 19, 21, 26, 32, 43, 50, 53, 56, 58, 61, 63},
        {0, 3, 6, 8, 11, 18, 21, 23, 26, 29, 50, 53, 56, 58, 61, 63},
    )))
    certify_hosts(hosts, 64, capacities[64])
    assert capacities[64] == 16
    for pair in combinations(hosts, 2):
        assert max(len(a - b) for a, b in options_for_components(pair)) <= 3
    largest = max(options_for_components(hosts), key=lambda part: len(part[0]))
    assert tuple(map(len, largest)) == (8, 8, 8)
    assert max(len(a - b) for a, b in combinations(largest, 2)) >= 6
    return check_mixture(hosts, 64, capacities)


if __name__ == "__main__":
    capacities, _ = exact_intervals(64)
    _, cliques, _ = clique_search(64)
    mixtures, edits = check_three_way_example(capacities)
    comparisons = 1
    deleted_checks = 0
    sampler = Random(526972)
    for width in (12, 17, 20, 31, 39, 48, 60, 64):
        best = list(islice(cliques((1 << width) - 1, capacities[width]), 36))
        for _ in range(4):
            hosts = tuple(points(mask) for mask in sampler.sample(best, 3))
            count, changes = check_mixture(hosts, width, capacities)
            deleted_checks += check_deleted_mixtures(hosts, width, capacities[width], sampler)
            mixtures += count
            edits += changes
            comparisons += 1
    print(f"{comparisons} exact host triples, {mixtures} verified component assignments")
    print(f"{4 * comparisons} root-wise variance identities, {edits} exact one-component edit bounds")
    print(f"{deleted_checks} mixtures with a prescribed deletion set")
    print("I64 example: every pair moves at most 3 points per component; three-way common component size is 8")
