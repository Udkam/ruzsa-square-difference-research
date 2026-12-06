"""Verify Hall allocation and overlap probabilities on real square fibres."""

from fractions import Fraction
from itertools import combinations, product
from math import isqrt

from check_stable_thin_wing_square_cuts import exact_intervals, maximum_matching


def square_gap(x, y):
    gap = abs(x - y)
    return gap > 0 and isqrt(gap) ** 2 == gap


def verify_hall_fixture():
    pools = [(0, 1, 2, 3), (0, 1, 4, 5), (2, 3, 4, 5)]
    copies = {(x, j): set(ns) for x, ns in enumerate(pools) for j in range(2)}
    matching = maximum_matching(copies)
    assert len(matching) == len(copies) == 6
    assert all(pair in copies[slot] for slot, pair in matching)
    assert len({pair for _, pair in matching}) == 6


def verify_probabilities(old, pools, fibres, exact=False):
    assert not any(square_gap(x, y) for x, y in combinations(old, 2))
    first, second = map(set, pools)
    assert not first & second and (first | second) <= old
    assert not set(fibres) & (first | second)
    anchor_pair = {}
    owner = {}
    for third, leaves in fibres.items():
        assert third in old and not any(square_gap(x, y) for x, y in combinations(leaves, 2))
        used_in_fibre = set()
        for y in leaves:
            assert y not in old and y not in owner
            blockers = {x for x in old if square_gap(x, y)}
            assert third in blockers and len(blockers) == 3
            a, = blockers & first
            c, = blockers & second
            assert not used_in_fibre & {a, c}
            used_in_fibre.update((a, c))
            anchor_pair[y] = a, c
            owner[y] = third
    assert len(set(anchor_pair.values())) == len(anchor_pair)

    edge_counts = [0, 0, 0]
    edges = []
    for y, z in combinations(owner, 2):
        if owner[y] == owner[z] or not square_gap(y, z):
            continue
        overlap = [i for i in range(2) if anchor_pair[y][i] == anchor_pair[z][i]]
        assert len(overlap) < 2
        edge_counts[overlap[0] + 1 if overlap else 0] += 1
        edges.append((y, z))

    rates = {x: Fraction(1, 2) if x in first else Fraction(1, 3) for x in first | second}
    theta = Fraction(1, 6)
    sites = sorted(rates)
    surplus = Fraction()
    cross_cost = Fraction()
    anchor_cost = Fraction()
    outcomes = 0
    for mask in product((0, 1), repeat=len(sites)):
        chosen = {x for x, use in zip(sites, mask) if use}
        probability = Fraction(1)
        for x in sites:
            probability *= rates[x] if x in chosen else 1 - rates[x]
        available = {y for y, pair in anchor_pair.items() if set(pair) <= chosen}
        surplus += probability * sum(max(0, len(available & set(fs)) - 1) for fs in fibres.values())
        cross_cost += probability * sum(y in available and z in available for y, z in edges)
        anchor_cost += probability * len(chosen)
        if exact:
            for size in range(1, len(available) + 1):
                for proposed in combinations(available, size):
                    if not any(square_gap(y, z) for y, z in combinations(proposed, 2)):
                        assert size <= len(chosen) + len({owner[y] for y in proposed})
        outcomes += 1

    expected_surplus = sum(
        len(fs) * theta - 1 + (1 - theta) ** len(fs) for fs in fibres.values()
    )
    assert surplus == expected_surplus
    assert cross_cost == theta * (
        theta * edge_counts[0] + Fraction(1, 3) * edge_counts[1] + Fraction(1, 2) * edge_counts[2]
    )
    assert anchor_cost == sum(rates.values())
    return outcomes, edge_counts, surplus, cross_cost


def main():
    verify_hall_fixture()
    capacities, _ = exact_intervals(40)
    old = {0, 2, 5, 8, 10, 15, 22, 29, 32, 34, 37, 39}
    assert len(old) == capacities[40]
    result = verify_probabilities(old, ({0, 2, 5}, {22, 29, 32}),
                                  {34: (18, 25), 37: (21, 36)}, exact=True)
    assert result[1] == [1, 0, 0]
    print(f"Exact I40: outcomes, cross edge counts, surplus, cross cost = {result}")

    old = {0, 3, 5, 11, 17, 24, 31, 58, 61}
    pools = ({0, 3}, {5, 11, 24, 31})
    fibres = {58: (9, 67), 61: (25, 12)}
    first = verify_probabilities(old, pools, fibres)
    second = verify_probabilities(old, pools[::-1], fibres)
    assert first[1][1] > 0 and second[1][2] > 0
    print(f"Actual I80, shared first anchor: {first}")
    print(f"Actual I80, shared second anchor: {second}")


if __name__ == "__main__":
    main()
