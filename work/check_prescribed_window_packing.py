"""Finite integer checks for universal packings of prescribed windows."""

from fractions import Fraction
from itertools import combinations
from math import floor, isqrt


def norm(x):
    return min(x - floor(x), floor(x) + 1 - x)


def markov_value(m):
    joins = sorted({Fraction(j, 2 * s) for s in range(1, m + 1)
                    for j in range(s + 1)})
    candidates = set(joins)
    for left, right in zip(joins, joins[1:]):
        lines = []
        for s in range(1, m + 1):
            yl, yr = s * norm(s * left), s * norm(s * right)
            slope = (yr - yl) / (right - left)
            lines.append((slope, yl - slope * left))
        for (a, b), (c, d) in combinations(lines, 2):
            if a != c:
                x = (d - b) / (a - c)
                if left <= x <= right:
                    candidates.add(x)
    return max((min(s * norm(s * x) for s in range(1, m + 1)), x)
               for x in candidates)


def twice_phase(v):
    numerator, power, factor = v, 4, 2
    while power <= v:
        numerator += factor * (v // power)
        power *= 4
        factor *= 2
    return numerator


def gap(h):
    r = isqrt(h)
    return min(h - r * r, (r + 1) ** 2 - h)


def greedy_layout(n, k):
    starts = [0]
    while len(starts) < k:
        for r in range(n, 10 * n):
            t = starts[-1] + r * r + r
            if all(gap(t - x) >= n for x in starts):
                starts.append(t)
                break
        else:
            raise AssertionError((n, starts))
    return starts


def check_geometry():
    for n in range(2, 22):
        start = next(h for h in range(n, n * n + n + 1) if gap(h) >= n)
        assert start == n * n + n
        for h in range(n, 3 * n * n):
            physical = all(isqrt(h + d) ** 2 != h + d
                           for d in range(1 - n, n))
            assert physical == (gap(h) >= n)
    for n, k in ((37, 5), (127, 8), (251, 10), (997, 9)):
        starts = greedy_layout(n, k)
        assert all(gap(v - u) >= n for u, v in combinations(starts, 2))
        print(f"n={n}, K={k}, starts={starts}")


def check_distinct_rows():
    n, m1, m2 = 101, 11, 13
    for op in ("sum", "difference"):
        for target in range(-n, 2 * n):
            candidates = [(x, target - x if op == "sum" else x + target)
                          for x in range(n)]
            candidates = [(x, y) for x, y in candidates if 0 <= y < n]
            hits = {(x % m1, y % m2) for x, y in candidates}
            assert len(hits) == len(candidates)
    for m in (m1, m2):
        for residue in range(m):
            row = range(residue, n, m)
            assert all(isqrt(v - u) ** 2 != v - u
                       for u, v in combinations(row, 2))


def check_mark_exposure():
    n, seed = 11, {0, 2, 5, 7, 10}
    for y in (seed, {10 - x for x in seed}, {x + 1 for x in seed if x < 10}):
        neighbours = {u: {v for v in range(n) if v != u
                          and isqrt(abs(v - u)) ** 2 == abs(v - u)}
                      for u in range(n)}
        assert all(not (neighbours[u] & y) for u in y)
        for mask in range(2**n):
            marks = {u for u in range(n) if mask & (1 << u)}
            outside = marks - y
            blocked = {v for u in outside for v in neighbours[u] & y}
            weight = sum(len(neighbours[u] & y) for u in outside)
            kept = {u for u in marks if not (neighbours[u] & marks)}
            assert len(blocked) <= weight
            assert kept & y == (marks & y) - blocked


if __name__ == "__main__":
    for m in (1, 2, 3, 4, 5, 8, 13):
        value, phase = markov_value(m)
        assert value > Fraction(3819, 10000)
        print(f"m={m}, lambda={value}, phase={phase}, coefficient={1/(4*value**2)}")
    assert markov_value(1)[0] == Fraction(1, 2)
    assert markov_value(2)[0] == Fraction(2, 5)
    assert markov_value(5)[0] == Fraction(5, 13)
    p, q = 1, 2
    while q < 150_000:
        assert p * p - 3 * p * q + q * q == -1
        assert min(s * min((s * p) % q, (-s * p) % q)
                   for s in range(1, q)) == p
        p, q = q, 3 * q - p
    for v in range(241):
        for s in range(1, 161):
            n2 = twice_phase(v + s * s) - twice_phase(v)
            assert (n2 & -n2) == (s & -s)
            assert min(n2 % (2 * s), (-n2) % (2 * s)) >= 1
    check_geometry()
    check_distinct_rows()
    check_mark_exposure()
    print("All finite arithmetic, CRT, mark exposure and geometric checks passed.")
