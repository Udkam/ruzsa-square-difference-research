"""Check exact old blockers and fourth-order cross repairs on a true host."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product

from check_first_square_capacity_increment import clique_search
from check_paired_three_blocker_leaves import PACKET_HOST, blockers
from check_shared_blockers_in_square_leaf_coalitions import independent, positive_square_difference


FIBRES = {52: {16, 36}, 55: {30}, 57: {21, 41}}
ANCHORS = {0, 5, 20, 31, 50}
BLOCKER_LISTS = {
    16: {0, 20, 52},
    36: {0, 20, 52},
    30: {5, 31, 55},
    21: {5, 20, 57},
    41: {5, 50, 57},
}


def square_edges(values):
    return {(x, y) for x, y in combinations(sorted(values), 2)
            if positive_square_difference(x, y)}


def check():
    _, _, extendable = clique_search(63)
    assert len(PACKET_HOST) == 16 and independent(PACKET_HOST)
    assert not extendable((1 << 63) - 1, 17)
    assert set(PACKET_HOST).isdisjoint(BLOCKER_LISTS)
    for third, group in FIBRES.items():
        for leaf in group:
            assert blockers(leaf, PACKET_HOST) == BLOCKER_LISTS[leaf]
            assert BLOCKER_LISTS[leaf] - ANCHORS == {third}
    assert square_edges(BLOCKER_LISTS) == {(16, 41), (21, 30)}

    third_band = range(52, 58)
    for window, offset in ((range(16, 22), 36), (range(30, 31), 25), (range(36, 42), 16)):
        visible = {x - y for x in third_band for y in window if positive_square_difference(y, x)}
        assert visible == {offset}
        assert all(y + offset == x for x, group in FIBRES.items() for y in group if y in window)
    assert 25 + 16 - 36 == 57 - 52 == 5

    totals = Counter()
    candidates = tuple(BLOCKER_LISTS)
    for bits in product((0, 1), repeat=len(candidates)):
        sampled = {y for y, bit in zip(candidates, bits) if bit}
        active = [group for group in FIBRES.values() if len(group & sampled) >= 2]
        retained = set().union(*active)
        cross = square_edges(retained)
        patched = retained - FIBRES[57] if cross else retained
        anchor_hits = {x for y in retained for x in BLOCKER_LISTS[y] if x in ANCHORS}
        old_hits = set().union(*(BLOCKER_LISTS[y] for y in patched))
        assert independent((set(PACKET_HOST) - old_hits) | patched)
        totals.update(initial=len(active), repair=len(cross), anchors=len(anchor_hits),
                      final=len(patched) - len(old_hits - ANCHORS),
                      final_anchors=len(old_hits & ANCHORS))
    probability = {key: Fraction(value, 32) for key, value in totals.items()}
    assert probability == {"initial": Fraction(1, 2), "repair": Fraction(1, 16),
                           "anchors": Fraction(19, 16), "final": Fraction(7, 16),
                           "final_anchors": Fraction(17, 16)}
    print("Exact D(63)=16. Three occupied third fibres with cardinalities 2, 1, 2.")
    print("All 32 Bernoulli outcomes checked. One cross edge costs 1/16, the singleton edge costs zero.")
    print("Net surplus over third blockers 7/16 before paying anchor deletions.")


if __name__ == "__main__":
    check()
