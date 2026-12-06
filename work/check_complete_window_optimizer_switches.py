"""Verify complete local optimizer switches and exact old-neighbor refunds."""

from collections import Counter
from itertools import combinations

from check_first_square_capacity_increment import clique_search
from check_joint_fractional_replacement_couplings import old_neighbors
from check_record_middle_digit_roots import capacities_from_ends, points, square_edges


def complete_options(cliques, capacities, start, width):
    mask = ((1 << width)-1) << start
    return {points(candidate) for candidate in cliques(mask, capacities[width])}


def switched(old, new):
    return tuple(sorted((set(old) - old_neighbors(old, new)) | set(new)))


def check_refund(old, templates, outer_capacity):
    union = tuple(sorted(set().union(*templates)))
    blocked = old_neighbors(old, union)
    deficit = outer_capacity - len(old)
    old_overlap = sum(len(old_neighbors(old, b)) for b in templates) - len(blocked)
    new_overlap = sum(map(len, templates)) - len(union)
    slack = sum(len(old_neighbors(old, b))-len(b)+deficit for b in templates)
    lower = (len(templates)-1)*deficit + old_overlap - new_overlap - slack
    for count in range(len(union)+1):
        for after in combinations(union, count):
            if square_edges(after):
                continue
            released = blocked - old_neighbors(old, after)
            assert len(union)-len(after)-len(released) >= lower
            assert len(switched(old, after)) <= outer_capacity


def check_exterior_plateau(capacities, cliques):
    old = (0, 2, 5, 7, 10, 12, 15, 17, 20, 22)
    assert capacities[23] == capacities[34] == len(old) == 10 and not square_edges(old)
    assert all(capacities[23]**5*u**3 > capacities[u]**5*23**3 for u in range(1, 23))
    left, right = (25, 27), (28, 30, 33)
    menu_left = complete_options(cliques, capacities, 23, 5)
    menu_right = complete_options(cliques, capacities, 28, 6)
    assert len(menu_left) == 5 and len(menu_right) == 2 and (len(left), len(right)) == (2, 3)
    for menu, selected in ((menu_left, left), (menu_right, right)):
        assert {b for b in menu if len(old_neighbors(old, b)) == len(b)} == {selected}
    assert old_neighbors(old, left) == {0, 2}
    assert old_neighbors(old, right) == {5, 12, 17}
    core = set(old) - {0, 2, 5, 12, 17}
    assert {b for b in menu_left if not old_neighbors(core, b)} == {left}
    assert {b for b in menu_right if not old_neighbors(core, b)} == {right}
    assert square_edges(left+right) == {(27, 28, 1)}
    for discarded, refund in ((27, {2}), (28, {12})):
        repaired = tuple(x for x in left+right if x != discarded)
        assert old_neighbors(old, left+right) - old_neighbors(old, repaired) == refund
        assert len(switched(old, repaired)) == 10
    for b in menu_left:
        for c in menu_right:
            check_refund(old, (b, c), 10)


def check_strict_record(capacities, cliques):
    n = 102
    old = (0, 2, 5, 7, 12, 17, 22, 24, 29, 34, 39, 44, 57, 62,
           67, 72, 77, 79, 84, 89, 91, 94, 96, 99, 101)
    assert capacities[n-1] == 24 < capacities[n] == len(old) == 25 and not square_edges(old)
    assert all(capacities[n]**5*u**3 > capacities[u]**5*n**3 for u in range(1, n))
    left, right, other = (10, 12), (17, 19, 22), (17, 20, 22)
    assert complete_options(cliques, capacities, 10, 3) == {left}
    assert complete_options(cliques, capacities, 17, 6) == {right, other}
    assert old_neighbors(old, left) == {12, 91}
    assert old_neighbors(old, right) == {17, 22, 44}
    core = set(old) - {12, 91, 17, 22, 44}
    assert square_edges(left+right) == {(10, 19, 3)}
    assert not square_edges(left+other)
    assert old_neighbors(core, other) == {24, 29, 84, 101}
    for discarded, refund in ((10, {91}), (19, {44})):
        repaired = tuple(x for x in left+right if x != discarded)
        assert old_neighbors(old, left+right) - old_neighbors(old, repaired) == refund
        assert len(switched(old, repaired)) == 25

    all_profiles, core_profiles = Counter(), Counter()
    for mask in cliques((1 << n)-1, capacities[n]):
        host = points(mask)
        profile = (sum(10 <= x < 13 for x in host), sum(17 <= x < 23 for x in host))
        all_profiles[profile] += 1
        if core.issubset(host):
            core_profiles[profile] += 1
    assert all_profiles == {(1, 2): 5, (2, 2): 10, (1, 3): 5}
    assert core_profiles == {(1, 2): 1, (2, 2): 1, (1, 3): 1}
    for b in (right, other):
        check_refund(old, (left, b), 25)


if __name__ == "__main__":
    adj, cliques, extendable = clique_search(102)
    capacities = capacities_from_ends(102, adj, extendable)
    check_exterior_plateau(capacities, cliques)
    check_strict_record(capacities, cliques)
    print("I23 to I34: both individually tight complete exterior replacements conflict when core is retained.")
    print("I102: exact optimizer profiles (1,2),(2,2),(1,3), with or without fixing the 20-point core.")
    print("Both examples recover full global size after one real cross-edge repair and one old-neighbor refund.")
