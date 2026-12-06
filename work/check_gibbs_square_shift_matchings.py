"""Finite exact checks for conditional weighted square-shift exchanges."""

from fractions import Fraction
from math import isqrt

from check_sunflower_square_shifts import independent_sets, maximum_matching_size, neighbours


def compatible_classes(core, width, adjacency):
    colors = []
    for root in range(1, isqrt(width-1) + 1):
        for sign in (-1, 1):
            row = frozenset(x + sign*root**2 for x in core)
            if min(row) < 0 or max(row) >= width:
                continue
            forbidden = row | neighbours(row, adjacency)
            for color in colors:
                if forbidden.isdisjoint(color):
                    color.update(row)
                    break
            else:
                colors.append(set(row))
    return colors


def check():
    checks = 0
    for width in range(2, 13):
        square = {j*j for j in range(1, isqrt(width-1) + 1)}
        adjacency = [
            frozenset(y for y in range(width) if abs(y-x) in square)
            for x in range(width)
        ]
        all_sets = independent_sets(width, adjacency)
        for core in all_sets:
            if not 1 <= len(core) <= 2:
                continue
            pinned = [a for a in all_sets if core <= a]
            for color in compatible_classes(core, width, adjacency):
                blocked = core | (neighbours(core, adjacency) - color)
                images = [a for a in all_sets if a.isdisjoint(blocked)]
                for z in (Fraction(1, 2), Fraction(1), Fraction(2)):
                    left = 0
                    for old in pinned:
                        free = sum(not adjacency[x] & (old - core) for x in color)
                        left += z**len(old) * (1+z)**free
                    right = z**len(core) * sum(z**len(a) for a in images)
                    assert left == right
                    checks += 1
        if width == 11:
            core = {0, 5}
            row = {1, 6}
            pinned = [a for a in all_sets if core <= a]
            assert (len(all_sets), len(pinned)) == (113, 16)
            for z, budget, bad_given_core, guarded_bad_given_core in (
                (1, 16, Fraction(11,16), Fraction(3,8)),
                (2, 252, Fraction(5,9), Fraction(8,21)),
            ):
                bad = [a for a in pinned if maximum_matching_size(row, a-core, adjacency) < 2]
                guarded = [a for a in bad if all(adjacency[x] & (a-core) for x in row)]
                assert sum(z**len(a) for a in pinned) == budget
                assert Fraction(sum(z**len(a) for a in bad), budget) == bad_given_core
                assert Fraction(sum(z**len(a) for a in guarded), budget) == guarded_bad_given_core
    print(f"{checks} exact weighted exchange identities checked; conditional I_11 examples passed")


if __name__ == "__main__":
    check()
