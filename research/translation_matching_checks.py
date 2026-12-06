"""Check complete translates and common deletions on small exact extremizers."""

from itertools import combinations
from math import isqrt

from square_block_experiment import extremizers


def positive_square(d):
    return d > 0 and isqrt(d) ** 2 == d


def safe(points):
    return all(not positive_square(y - x) for x, y in combinations(sorted(points), 2))


def first_safe_shift(points, n):
    signed_diffs = {a - b for a in points for b in points}
    for h in range(1, n*n + n + 1):
        by_differences = not any(positive_square(abs(h+d)) for d in signed_diffs)
        actual = set(points) | {a+h for a in points}
        assert by_differences == safe(actual)
        if by_differences:
            return h
    raise AssertionError("The gap between two consecutive squares always works.")


def check_deletions(points, shifts):
    # Enumerate the subsets directly to measure the minimum number of removed digits.
    retained = set(points)
    for count in range(len(points)+1):
        for removed in combinations(points, count):
            subset = retained.difference(removed)
            if safe({a+u for a in subset for u in shifts}):
                losses = count
                break
        else:
            continue
        break
    # Build witnesses independently, using positive upper-row differences only.
    gaps = {v-u for u, v in combinations(sorted(shifts), 2)}
    candidates = {tuple(sorted((a,b))) for h in gaps for a in points for b in points
                  if positive_square(h+a-b)}
    # The largest matching can include the one-point witness for a square shift.
    matchings = {frozenset(): 0}
    for a, b in sorted(candidates):
        used_here = {a,b}
        for used, size in list(matchings.items()):
            if not used_here & used:
                after = used | used_here
                matchings[after] = max(matchings.get(after, 0), size+1)
    largest = max(matchings.values())
    assert largest <= losses
    return largest, losses


if __name__ == "__main__":
    for n in (9, 16, 25, 36):
        sets = extremizers(n)
        first = [first_safe_shift(a, n) for a in sets]
        print(f"n={n}, D={len(sets[0])}, extremizers={len(sets)}, "
              f"first safe shift min/max={min(first)}/{max(first)}")
    n = 25
    a = extremizers(n)[0]
    for shifts in ((0,29,58,87), (0,27,69,92), (0,36)):
        matching, loss = check_deletions(a, shifts)
        print(f"n={n}, low={a}, shifts={shifts}, matching={matching}, minimum deletions={loss}")
