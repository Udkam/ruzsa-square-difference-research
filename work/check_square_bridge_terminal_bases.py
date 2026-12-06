"""Enumerate actual square-bridge path families for all 15 optimal interval pairs."""

from collections import Counter
from functools import cache
from itertools import product


SQUARES = {1, 4, 9, 16, 25, 36}


def positions(mask):
    while mask:
        point = mask & -mask
        yield point.bit_length() - 1
        mask ^= point


@cache
def optimal_sets(mask):
    if not mask:
        return (0,)
    x = mask.bit_length() - 1
    point = 1 << x
    neighbors = sum(point >> square for square in SQUARES if square <= x)
    without = optimal_sets(mask ^ point)
    with_point = tuple(point | other for other in optimal_sets(mask & ~(point | neighbors)))
    size = max(without[0].bit_count(), with_point[0].bit_count())
    return tuple(candidate for candidate in without + with_point if candidate.bit_count() == size)


def check_pair(red, blue):
    support = red ^ blue
    left = [x for x in positions(support) if x < 14]
    right = [x for x in positions(support) if x >= 25]

    def bridges(x, visited):
        if x >= 25:
            yield visited
            return
        for y in positions(support & ~visited):
            if y >= 14 and abs(y - x) in SQUARES:
                yield from bridges(y, visited | (1 << y))

    used_sets = {0}
    for x in left:
        options = list(bridges(x, 1 << x))
        added = {used | path for used in used_sets for path in options if not used & path}
        used_sets.update(added)
    left_mask, right_mask = (sum(1 << x for x in side) for side in (left, right))
    pairs = {(used & left_mask, used & right_mask) for used in used_sets}
    size = max(p.bit_count() for p, _ in pairs)
    bases = {(p, q) for p, q in pairs if p.bit_count() == size}
    left_bases, right_bases = {p for p, _ in bases}, {q for _, q in bases}
    assert bases == set(product(left_bases, right_bases))

    def priority(mask, order):
        return tuple((mask >> x) & 1 for x in order)

    left_best = max(left_bases, key=lambda p: priority(p, left))
    right.reverse()
    right_best = max(right_bases, key=lambda q: priority(q, right))
    assert (left_best, right_best) in bases
    for side, chosen, index in ((left, left_best, 0), (right, right_best, 1)):
        prefix = 0
        for x in side:
            prefix |= 1 << x
            attainable = max((pair[index] & prefix).bit_count() for pair in pairs)
            assert (chosen & prefix).bit_count() == attainable
    return size, len(left) + len(right), len(bases)


if __name__ == "__main__":
    red_sets = optimal_sets((1 << 25) - 1)
    blue_sets = [mask << 14 for mask in optimal_sets((1 << 24) - 1)]
    ranks = Counter()
    prefixes = base_pairs = 0
    for red, blue in product(red_sets, blue_sets):
        size, cuts, pairs = check_pair(red, blue)
        ranks[size] += 1
        prefixes += cuts
        base_pairs += pairs
    assert ranks == {3: 1, 4: 3, 5: 10, 6: 1}
    assert (prefixes, base_pairs) == (164, 59)
    print(f"{sum(ranks.values())} extremal pairs, {prefixes} prefix maxima, {base_pairs} base pairs")
    print(f"Maximum bridge counts: {dict(sorted(ranks.items()))}")
