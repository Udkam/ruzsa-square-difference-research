"""Check an exact abstract rank-three example on the affine plane over F_3."""

from collections import Counter
from itertools import combinations, product

from check_stable_thin_wing_square_cuts import maximum_matching


def line_system():
    def point(x, y):
        return 3 * x + y

    vertical = [frozenset(point(x, y) for y in range(3)) for x in range(3)]
    nonvertical = [
        frozenset(point(x, (slope * x + intercept) % 3) for x in range(3))
        for slope, intercept in product(range(3), repeat=2)
    ]
    return vertical + nonvertical


def main():
    old = set(range(9))
    lines = line_system()
    assert len(lines) == 12
    assert all(len(line) == 3 for line in lines)
    assert all(len(left & right) <= 1 for left, right in combinations(lines, 2))
    pair_counts = Counter(pair for line in lines for pair in combinations(sorted(line), 2))
    assert set(pair_counts) == set(combinations(sorted(old), 2))
    assert all(count == 1 for count in pair_counts.values())

    neighbours = {x: set() for x in range(len(old) + len(lines))}
    for index, blockers in enumerate(lines):
        leaf = len(old) + index
        for x in blockers:
            neighbours[x].add(leaf)
            neighbours[leaf].add(x)
        neighbours[leaf].add(len(old) + (index ^ 1))
    assert max(len(neighbours[x] & neighbours[y])
               for x, y in combinations(neighbours, 2)) == 1

    largest = 0
    checked = 0
    for choices in product((-1, 0, 1), repeat=len(lines) // 2):
        keep = [lines[2 * block + side] for block, side in enumerate(choices) if side >= 0]
        blocked = set().union(*keep)
        assert len(blocked) >= len(keep)
        largest = max(largest, len(old) - len(blocked) + len(keep))
        checked += 1
    assert largest == len(old)

    coalitions = 0
    for width in range(8):
        for coalition in map(set, combinations(sorted(old), width)):
            assert sum(line <= coalition for line in lines) <= width
            coalitions += 1
    assert len(lines) > len(old)

    owner = {leaf: center for center, leaf in maximum_matching(
        {x: [i for i, line in enumerate(lines) if x in line] for x in old}
    )}
    assert len(owner) == len(old)
    owner_counts = Counter(owner.values())
    for leaf, line in enumerate(lines):
        if leaf not in owner:
            owner[leaf] = min(line, key=lambda x: (owner_counts[x], x))
            owner_counts[owner[leaf]] += 1
    assert all(center in lines[leaf] for leaf, center in owner.items())
    print(
        f"Old maximum independent set={largest}, exterior triples={len(lines)}, "
        f"common-neighbour cap=1, external independent subsets={checked}, "
        f"tested small coalitions={coalitions}, ownership={dict(sorted(owner_counts.items()))}"
    )


if __name__ == "__main__":
    main()
