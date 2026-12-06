"""Exact integer checks of simultaneous capacity deficits at shifted cuts."""

from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import isqrt

from check_wide_exchange_paths import maximum_independent


def root_interval(n):
    scale = 10**9
    lower = isqrt(n * scale**2)
    upper = lower + int(lower**2 != n * scale**2)
    return Fraction(lower, scale), Fraction(upper, scale)


def support_point(d):
    length = 23
    lower, upper = root_interval(length)
    for n, capacity in enumerate(d):
        if n != length:
            assert capacity - 2 * root_interval(n)[0] < d[length] - 2 * upper
    for step in range(1, length + 1):
        left_lo, left_hi = root_interval(length - step)
        right_lo, right_hi = root_interval(length + step)
        minimum_gap = 2 * (2 * lower - left_hi - right_hi)
        maximum_gap = 2 * (2 * upper - left_lo - right_lo)
        scalar_gap = 2 * d[length] - d[length - step] - d[length + step]
        assert 0 < minimum_gap <= maximum_gap <= scalar_gap
    return length


def inspect_all_hosts(d, length):
    host_count = 0
    pair_count = 0
    at_46 = Counter()
    for size in range(length, 2 * length + 1):
        for host in maximum_independent(range(size), True):
            assert len(host) == d[size]
            host_count += 1
            points = set(host)
            cdf = [0]
            for i in range(size):
                cdf.append(cdf[-1] + int(i in points))
            counts = [cdf[i + length] - cdf[i] for i in range(size - length + 1)]
            if size == 46:
                at_46[max(counts)] += 1
            assert counts.count(d[length]) <= 1
            for x, y in combinations(range(len(counts)), 2):
                step = y - x
                intersection = cdf[x + length] - cdf[y]
                union = cdf[y + length] - cdf[x]
                assert counts[x] + counts[y] == intersection + union
                assert counts[x] + counts[y] <= d[length - step] + d[length + step]
                pair_count += 1
            starts = list(range(len(counts)))
            nested_sum = sum(
                cdf[length + end] - cdf[start]
                for start, end in zip(starts, reversed(starts))
            )
            assert nested_sum == sum(counts)
            assert sum(counts) <= sum(
                d[length + end - start]
                for start, end in zip(starts, reversed(starts))
            )
    return host_count, pair_count, at_46


def square_matching(left, right):
    shared = left & right
    left, right = left - shared, right - shared
    partners = {}
    edges = {
        x: [y for y in right if isqrt(abs(x - y)) ** 2 == abs(x - y)]
        for x in left
    }

    def augment(x, seen):
        for y in edges[x]:
            if y in seen:
                continue
            seen.add(y)
            if y not in partners or augment(partners[y], seen):
                partners[y] = x
                return True
        return False

    return sum(augment(x, set()) for x in left)


def inspect_matched_templates(d, length):
    full = set(next(maximum_independent(range(length), True)))
    templates = [full, *(full - {x} for x in sorted(full))]
    count = 0
    exact_matches = []
    for step in range(1, length + 1):
        curvature = 2 * d[length] - d[length - step] - d[length + step]
        for left in templates:
            for original_right in templates:
                right = {y + step for y in original_right}
                matched = square_matching(left, right)
                deficit = 2 * d[length] - len(left) - len(right)
                assert matched >= max(0, curvature - deficit)
                count += 1
                if left == original_right == full:
                    exact_matches.append(matched)
    return count, min(exact_matches), max(exact_matches)


def inspect_all_square_steps(d, length):
    seed = set(next(maximum_independent(range(length), True)))
    root_cases = 0
    placements = 0
    for host_step in (2, 3, 5, 7):
        size = host_step**2 * length + 100
        host = {37 + host_step**2 * x for x in seed}
        for root in range(1, 1 + isqrt((size - 1) // (length - 1))):
            step = root**2
            counts = [
                sum(x + step * i in host for i in range(length))
                for x in range(size - step * (length - 1))
            ]
            assert root != host_step or max(counts) == d[length]
            for deficit in (0, 1):
                reach = max(
                    shift for shift in range(length + 1)
                    if 2 * d[length] - d[length - shift] - d[length + shift] <= 2 * deficit
                )
                assert reach < length
                hits = sum(n >= d[length] - deficit for n in counts)
                assert hits <= (1 + reach) * (len(host) // (d[length] - deficit))
            root_cases += 1
            placements += len(counts)
    return root_cases, placements


if __name__ == "__main__":
    capacity = [maximum_independent(range(n)) for n in range(47)]
    support = support_point(capacity)
    num_hosts, num_pairs, hist = inspect_all_hosts(capacity, support)
    assert hist == {7: 84, 8: 102, 9: 24, 10: 4}
    print("Certified maximizer on [0,46] of D(n)-2 sqrt(n):", support)
    print("All 23 finite curvatures positive; extremizers and pairs:", num_hosts, num_pairs)
    print("Maximum count in any length-23 subwindow of all exact I_46 hosts:", sorted(hist.items()))
    print("True cross-square matching checks (cases, exact min/max):",
          inspect_matched_templates(capacity, support))
    print("All square steps in four dilated hosts (roots, placements):",
          inspect_all_square_steps(capacity, support))
