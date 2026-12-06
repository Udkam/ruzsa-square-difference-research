"""Verify shared old and cross deletions on three windows of an exact host."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product

from check_first_square_capacity_increment import clique_search
from check_paired_three_blocker_leaves import SHADOW_HOST, blockers
from check_shared_blockers_in_square_leaf_coalitions import independent, positive_square_difference


def square_edges(values):
    return [(x, y) for x, y in combinations(sorted(values), 2)
            if positive_square_difference(x, y)]


def check():
    _, _, extendable = clique_search(61)
    assert len(SHADOW_HOST) == 16 and independent(SHADOW_HOST)
    assert not extendable((1 << 61) - 1, 17)

    candidates = (7, 16, 52)
    windows = [range(y, y + 2) for y in candidates]
    assert all(len(square_edges(window)) == 1 for window in windows)
    visible = [{y - x for x in windows[i] for y in windows[j]
                if positive_square_difference(x, y)}
               for i, j in ((0, 1), (1, 2), (0, 2))]
    assert visible == [{9}, {36}, set()]

    blocker_lists = {y: blockers(y, SHADOW_HOST) for y in candidates}
    assert blocker_lists == {7: {3, 8, 32}, 16: {0, 15, 32}, 52: {3, 27, 53}}
    old_union = set().union(*blocker_lists.values())
    assert len(old_union) == 7
    p = Fraction(1, 3)
    joint_expected = sum(1 - (1 - p) ** sum(x in B for B in blocker_lists.values())
                         for x in old_union)
    assert joint_expected == Fraction(25, 9)
    star_repair = 2 * p * p - p ** 3
    assert star_repair == Fraction(5, 27)

    totals = Counter()
    for offsets in product((-1, 0, 1), repeat=3):
        sampled = {y for y, translation in zip(candidates, offsets) if translation == 0}
        cross = square_edges(sampled)
        repairs = {16} if cross else set()
        patched = sampled - repairs
        assert independent(patched)
        before = set().union(*(blocker_lists[y] for y in sampled))
        after = set().union(*(blocker_lists[y] for y in patched))
        assert independent((set(SHADOW_HOST) - after) | patched)
        totals.update(separate=sum(len(blocker_lists[y]) for y in sampled),
                      before=len(before), after=len(after), cross_edges=len(cross),
                      repairs=len(repairs), patched=len(patched))

    assert Fraction(totals["separate"], 27) == 3
    assert Fraction(totals["before"], 27) == joint_expected
    assert Fraction(totals["after"], 27) == Fraction(7, 3)
    assert Fraction(totals["cross_edges"], 27) == Fraction(2, 9)
    assert Fraction(totals["repairs"], 27) == star_repair
    assert Fraction(totals["patched"], 27) == Fraction(22, 27)
    print("Exact D(61)=16; all 27 three-window phase choices verified.")
    print("Old cost: 3 separate, 25/9 joint, 7/3 after repair.")
    print("Cross cost: 2/9 edge count, 5/27 exact cover; repaired size 22/27.")


if __name__ == "__main__":
    check()
