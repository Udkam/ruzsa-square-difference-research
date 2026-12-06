"""Check the exact plateau example and square-root counting in the draft."""

from collections import Counter
from math import isqrt

from check_first_square_capacity_increment import clique_search


def is_positive_square(value):
    return value > 0 and isqrt(value) ** 2 == value


def divisor_count(value):
    return 2 * sum(value % divisor == 0 for divisor in range(1, isqrt(value) + 1)) - (
        is_positive_square(value)
    )


def check_plateau():
    length, width = 23, 9
    old = {0, 2, 5, 7, 10, 12, 15, 17, 20, 22}
    adjacency, _, extendable = clique_search(length + 11)
    assert len(old) == 10 and all(i < length for i in old)
    assert all(adjacency[i] & (1 << j) for i in old for j in old if i != j)
    assert not extendable((1 << (length + width)) - 1, 11)
    endpoint = length - 1
    leaves = [endpoint + root**2 for root in range(1, 4)]
    assert all(length <= leaf < length + width for leaf in leaves)
    actual = [
        {z for z in old - {endpoint} if is_positive_square(leaf - z)}
        for leaf in leaves
    ]
    assert actual == [{7}, {10, 17}, {15}]
    print("D(23) = D(32) = 10; extra blockers for leaves 23, 26, 31 verified")
    assert not extendable((1 << (length + 11)) - 1, 11)
    interior = 15
    interior_leaves = [leaf for leaf in range(length, length + 11)
                       if is_positive_square(leaf - interior)]
    assert interior_leaves == [24, 31]
    assert [{z for z in old - {interior} if is_positive_square(leaf - z)}
            for leaf in interior_leaves] == [{20}, {22}]
    print("D(34) = 10; all extra blockers of label 15 are at depths 1 and 3")

    prime_roots = (2, 3)
    for anchor, expected_old, expected_local in (
        (22, [{10, 17, 22}, {15, 22}], [{10, 22}, {22}]),
        (20, [{15, 20}, {20}], [{20}, {20}]),
    ):
        prime_leaves = [anchor + root**2 for root in prime_roots]
        assert all(length <= leaf < length + width for leaf in prime_leaves)
        assert not is_positive_square(prime_leaves[1] - prime_leaves[0])
        neighbours = [
            {z for z in old if is_positive_square(leaf - z)}
            for leaf in prime_leaves
        ]
        assert neighbours == expected_old
        local = [
            {z for z in targets if (leaf - z) % (root**2) == 0}
            for leaf, root, targets in zip(prime_leaves, prime_roots, neighbours)
        ]
        assert local == expected_local
        assert any(a != b for a in neighbours[0] for b in neighbours[1])
        shallow_local = [
            {z for z in targets if length - z <= width} for targets in local
        ]
        assert not any(a != b for a in shallow_local[0] for b in shallow_local[1])
    print("Two prime quotient matchings on the exact I_23 plateau verified")


def check_root_counting():
    for lower_root in (100, 211, 1000):
        width = lower_root // 100
        good = []
        for q in range(lower_root, 2 * lower_root + 1):
            nearest_lower = isqrt(3 * q * q)
            distance = min(3 * q * q - nearest_lower**2, (nearest_lower + 1)**2 - 3 * q * q)
            if distance > width:
                good.append(q)
        assert len(good) > 0.95 * lower_root

        # Examine both signs, allowing any integer z at the sampled displacements.
        differences_per_q = Counter()
        for q in good:
            differences = set()
            for leaf_root in (q, 2 * q):
                for offset in range(-6, 7):
                    if offset:
                        difference = leaf_root**2 - (leaf_root + offset)**2
                        assert abs(difference) >= 2 * lower_root - 1
                        differences.add(difference)
            differences_per_q.update(differences)
        assert all(count <= 2 * divisor_count(abs(difference))
                   for difference, count in differences_per_q.items())
        print(f"Q={lower_root}: {len(good)} good shifts, {len(differences_per_q)} checked displacements")


if __name__ == "__main__":
    check_plateau()
    check_root_counting()
