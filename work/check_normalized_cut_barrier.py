"""Verify a real two-donor gain missed by every normalized cut lower bound."""

from itertools import combinations
from math import isqrt, log

from check_first_square_capacity_increment import clique_search


def square_edge(left, right):
    gap = abs(left - right)
    return gap > 0 and isqrt(gap) ** 2 == gap


def blocker_neighbourhood(host, selected):
    return {a for a in host if any(square_edge(a, d) for d in selected)}


def check_cut_gap():
    host = {0, 2, 5, 7, 10, 13, 15}
    donors = (17, 21, 25, 29)
    edges = set(zip(donors, donors[1:]))
    assert {pair for pair in combinations(donors, 2) if square_edge(*pair)} == edges
    assert [blocker_neighbourhood(host, {d}) for d in donors] == [{13}, {5}, {0}, {13}]

    _, _, exists = clique_search(30)
    early = (1 << 17) - 1
    late = (1 << 30) - 1
    support = sum(1 << v for v in host.union(donors))
    assert exists(early, 7) and not exists(early, 8)
    assert exists(late, 10) and not exists(late, 11)
    assert exists(support, 8) and not exists(support, 9)
    assert all(not square_edge(*pair) for pair in combinations(host, 2))

    left, right = set(donors[::2]), set(donors[1::2])
    table = {}
    for size in range(5):
        for selected in combinations(donors, size):
            if any(pair in edges for pair in combinations(selected, 2)):
                continue
            selected_set = set(selected)
            left_blockers = blocker_neighbourhood(host, selected_set & left)
            right_blockers = blocker_neighbourhood(host, selected_set & right)
            true_gain = size - len(left_blockers | right_blockers)
            cut_bound = size - len(left_blockers) - len(right_blockers)
            table[selected] = (true_gain, cut_bound)

    assert len(table) == 8
    assert max(true_gain for true_gain, _ in table.values()) == 1
    assert max(cut_bound for _, cut_bound in table.values()) == 0
    assert [selected for selected, (gain, _) in table.items() if gain == 1] == [(17, 29)]
    return len(table)


def check_rank_zero_alphabet():
    modulus = 205**2
    low_digits = (0, 2, 8, 14, 77, 79, 85, 96, 103, 109, 111, 181)
    digits = sorted(r + 205 * j for r in low_digits for j in range(205))
    square_residues = {j * j % modulus for j in range(modulus)}
    assert len(digits) == 2460 and min(digits) == 0 and max(digits) < modulus
    for a, b in combinations(digits, 2):
        assert b - a not in square_residues and modulus + a - b not in square_residues
    return len(digits) * (len(digits) - 1) // 2, log(len(digits)) / log(modulus)


if __name__ == "__main__":
    print("Feasible selections compared in the four-point path:", check_cut_gap())
    print("Rank-zero residue pairs and copy-count exponent:", check_rank_zero_alphabet())
