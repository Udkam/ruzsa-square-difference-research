"""Finite tests of true private leaves, contact bands, and donor capacity."""

from itertools import combinations
from math import isqrt

from check_square_window_capped_capacity import largest_independent_set


def square_edge(x, y):
    gap = abs(x - y)
    return gap > 0 and isqrt(gap) ** 2 == gap


def order_private_leaves(target_count, gap_root):
    targets = [i * gap_root ** 2 for i in range(target_count)]
    chosen = set(targets)
    children = {}
    for parent in targets[:-1]:
        leaves = []
        for root in range(gap_root // 2 + 1, (2 * gap_root + 2) // 3):
            leaf = parent + root ** 2
            if leaf in chosen or any(square_edge(leaf, p) for p in chosen if p != parent):
                continue
            leaves.append(leaf)
            chosen.add(leaf)
            if len(leaves) == 2:
                break
        assert len(leaves) == 2
        children[parent] = leaves
    for parent, leaves in children.items():
        for leaf in leaves:
            assert {x for x in chosen if square_edge(leaf, x)} == {parent}
    return targets, children


def true_capacity(points):
    for size in range(len(points), -1, -1):
        if any(
            all(not square_edge(x, y) for x, y in combinations(candidate, 2))
            for candidate in combinations(points, size)
        ):
            return size
    raise AssertionError("The empty set must be legal.")


def check_small_contact_prefixes():
    targets, children = order_private_leaves(4, 48)
    support = targets + [leaf for pair in children.values() for leaf in pair]
    for i, target in enumerate(targets):
        before = [s for s in support if s < target]
        assert true_capacity(before) == 2 * i
        assert true_capacity(before + [target]) == 2 * i + 1


def main():
    check_small_contact_prefixes()
    target_count = 48
    anchor = 10 ** 17
    guard = 5 * 7 * 11
    period = 25
    residues = [s for s in range(period) if s % 5 in (0, 2)]
    targets, children = order_private_leaves(target_count, 512)
    exact_prefix = {
        0, 2, 5, 7, 10, 15, 20, 22, 28, 33, 50, 52, 55, 57, 60, 62, 65, 67,
        70, 72,
    }
    guard_squares = {x * x % guard for x in range(guard)}
    offset = min(range(guard), key=lambda a: sum(
        (anchor + a - x) % guard in guard_squares for x in exact_prefix
    ))
    old = {x for x in exact_prefix if (anchor + offset - x) % guard not in guard_squares}
    assert all(not square_edge(x, y) for x, y in combinations(old, 2))

    def place(residue, x):
        return anchor + offset + guard ** 2 * (residue + period * x)

    copies = [
        [place(residue, x) for x in targets + [leaf for pair in children.values() for leaf in pair]]
        for residue in residues
    ]
    assert all(not square_edge(x, y) for x in old for copy in copies for y in copy)
    checked_pairs = 0
    for i, first in enumerate(copies):
        for second in copies[:i]:
            for x in first:
                for y in second:
                    assert x != y and not square_edge(x, y)
                    checked_pairs += 1

    jumps = sorted(
        [place(residue, target) + 1 for residue in residues for target in targets]
        + [place(residue, pair[1]) + 1 for residue in residues for pair in children.values()]
    )
    previous_width = anchor
    size = len(old)
    for width in jumps:
        assert (size + 1) ** 4 * previous_width ** 3 > size ** 4 * width ** 3
        previous_width = width
        size += 1

    local_independence = largest_independent_set(target_count)((1 << target_count) - 1).bit_count()
    minimum_donors = (target_count + local_independence - 1) // local_independence
    assert local_independence == 14 and minimum_donors == 4
    print(f"{checked_pairs} cross-copy integer pairs, {len(jumps)} strict tilted records")
    print(f"{target_count} target bands with {len(residues)} units each "
          f"require at least {minimum_donors} donors for complete coverage")


if __name__ == "__main__":
    main()
