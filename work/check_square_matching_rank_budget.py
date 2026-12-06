"""Check matching allocations on exact small square-difference graphs."""

from functools import cache
from math import isqrt


def square_edge(a, b):
    distance = abs(a - b)
    return distance > 0 and isqrt(distance) ** 2 == distance


@cache
def independent_subsets(start, stop):
    subsets = [()]
    for x in range(start, stop):
        subsets.extend(group + (x,) for group in list(subsets)
                       if all(not square_edge(x, y) for y in group))
    return tuple(subsets)


@cache
def maximum_matchings(red, blue):
    if not red or not blue:
        return ((),)
    x, *rest = red
    best = list(maximum_matchings(tuple(rest), blue))
    for y in blue:
        if not square_edge(x, y):
            continue
        remainder = tuple(v for v in blue if v != y)
        matches = tuple(((x, y),) + suffix
                        for suffix in maximum_matchings(tuple(rest), remainder))
        if len(matches[0]) > len(best[0]):
            best = list(matches)
        elif len(matches[0]) == len(best[0]):
            best.extend(matches)
    return tuple(best)


def wing_paths(old, new, left, right):
    adjacency = {}
    for x, y in set(old) ^ set(new):
        adjacency.setdefault(x, set()).add(y)
        adjacency.setdefault(y, set()).add(x)
    unseen = set(adjacency)
    across = 0
    while unseen:
        component = {unseen.pop()}
        frontier = list(component)
        while frontier:
            x = frontier.pop()
            for y in adjacency[x] & unseen:
                unseen.remove(y)
                component.add(y)
                frontier.append(y)
        endpoints = [x for x in component if len(adjacency[x]) == 1]
        if any(x < left for x in endpoints) and any(x >= right for x in endpoints):
            assert len(endpoints) == 2
            assert len(component) % 2 == 0
            assert all(left <= x < right for x in component if x not in endpoints)
            across += 1
    return across


def check_opposite_wings():
    cases = 0
    core_matchings = 0
    for width in range(2, 9):
        for left in range(1, width):
            for right in range(left, width):
                for a in independent_subsets(0, right):
                    for b in independent_subsets(left, width):
                        red = tuple(x for x in a if x not in b)
                        blue = tuple(y for y in b if y not in a)
                        core_red = tuple(x for x in red if x >= left)
                        core_blue = tuple(y for y in blue if y < right)
                        r_left = len(maximum_matchings(red, core_blue)[0])
                        r_right = len(maximum_matchings(core_red, blue)[0])
                        full = maximum_matchings(red, blue)
                        cases += 1
                        for old in maximum_matchings(core_red, core_blue):
                            required = len(full[0]) + len(old) - r_left - r_right
                            assert required >= 0
                            old_red = {x for x, _ in old}
                            old_blue = {y for _, y in old}
                            candidates = [new for new in full
                                          if old_red <= {x for x, _ in new}
                                          and old_blue <= {y for _, y in new}
                                          and sum(x >= left for x, _ in new) == r_right
                                          and sum(y < right for _, y in new) == r_left]
                            assert candidates
                            assert all(wing_paths(old, new, left, right) == required
                                       for new in candidates)
                            core_matchings += 1
    return cases, core_matchings


def check_expanding_cores():
    cores = ((3, 6), (2, 7), (1, 8), (0, 9))
    cases = 0
    for a in independent_subsets(0, 9):
        for b in independent_subsets(*cores[0]):
            red = tuple(x for x in a if x not in b)
            blue = tuple(y for y in b if y not in a)

            def rank_at(lo, hi):
                rows = tuple(x for x in red if lo <= x < hi)
                return len(maximum_matchings(rows, blue)[0])

            total = 0
            for (lo, hi), (new_lo, new_hi) in zip(cores, cores[1:]):
                old = rank_at(lo, hi)
                new = rank_at(new_lo, new_hi)
                loss = rank_at(new_lo, hi) + rank_at(lo, new_hi) - old - new
                assert 0 <= loss <= new - old
                total += loss
            assert total <= rank_at(*cores[-1]) - rank_at(*cores[0])
            cases += 1
    return cases


if __name__ == "__main__":
    cases, core_matchings = check_opposite_wings()
    print("opposite-wing supports", cases, "prescribed core matchings", core_matchings,
          "expanding-core chains", check_expanding_cores())
