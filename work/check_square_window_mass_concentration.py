from bisect import bisect_left
from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import combinations
from math import gcd, isqrt
from random import Random

from check_first_square_capacity_increment import clique_search


@lru_cache(maxsize=None)
def optimum(length):
    _, _, exists = clique_search(length)
    mask = (1 << length) - 1
    for size in range(1, length + 2):
        if not exists(mask, size):
            return size - 1
    raise AssertionError("Unreachable capacity")


def square_edge(x, y):
    distance = abs(x - y)
    return distance > 0 and isqrt(distance) ** 2 == distance


def independent_sample(length, width, root, random):
    _, solutions, _ = clique_search(width)
    base = next(solutions((1 << width) - 1, optimum(width)))
    points = {root**2 * x for x in range(width) if base >> x & 1}
    candidates = random.sample(range(length), min(length, 4 * width))
    for x in candidates:
        if x not in points and all(not square_edge(x, y) for y in points):
            points.add(x)
    assert all(not square_edge(x, y) for x, y in combinations(points, 2))
    return points


def footprint(points, length, width, root, threshold):
    step = root**2
    by_fibre = defaultdict(list)
    for point in points:
        residue = point % step
        by_fibre[residue].append(point // step)
    covered = set()
    expanded = []
    total_rich = 0
    for residue, entries in by_fibre.items():
        entries.sort()
        upper = (length - 1 - residue) // step
        end = 0
        for start in range(upper - width + 2):
            first = bisect_left(entries, start)
            last = bisect_left(entries, start + width)
            if last - first < threshold:
                continue
            total_rich += 1
            covered.update(residue + step * index for index in entries[first:last])
            if start >= end:
                end = start + width
                expanded.append((residue, start - width + 1, end + width - 1))
    assert len(expanded) * threshold <= len(points)
    reconstructed = {
        residue + step * index
        for residue, low, high in expanded
        for index in by_fibre[residue]
        if low <= index < high
    }
    assert covered <= reconstructed
    return covered, expanded, total_rich


def check_footprints():
    random = Random(20261126)
    comparisons = 0
    rich_windows = 0
    positive_overlaps = 0
    for width in (12, 18, 24, 32, 38):
        for q0 in (2, 3, 4, 6):
            length = 16 * q0**2 * width
            roots = range(q0, 2 * q0)
            for planted_root in (q0, 2 * q0 - 1):
                points = independent_sample(length, width, planted_root, random)
                for threshold in (2, max(2, optimum(width) // 2), optimum(width)):
                    windows = {
                        root: footprint(points, length, width, root, threshold)
                        for root in roots
                    }
                    rich_windows += sum(result[2] for result in windows.values())
                    for q, r in combinations(roots, 2):
                        left, left_cover, _ = windows[q]
                        right, right_cover, _ = windows[r]
                        d = gcd(q, r)
                        common_length = 1 + ((3 * width - 3) * d**2) // max(q, r)**2
                        overlap = len(left & right)
                        assert overlap <= len(left_cover) * len(right_cover) * optimum(common_length)
                        positive_overlaps += overlap > 0
                        comparisons += 1
    return comparisons, rich_windows, positive_overlaps


def check_exact_fibres():
    checked = 0
    gaps = 0
    for width, root in ((5, 2), (7, 2), (10, 2), (12, 2), (4, 3), (5, 3), (6, 3)):
        modulus = root**2
        length = width * modulus
        capacity = optimum(width)
        size = optimum(length)
        quotient, remainder = divmod(size, capacity)
        _, all_sets, _ = clique_search(length)
        for mask in all_sets((1 << length) - 1, size):
            counts = [0] * modulus
            for x in range(length):
                if mask >> x & 1:
                    counts[x % modulus] += 1
            assert max(counts) <= capacity
            for slack in range(capacity):
                rich = [count for count in counts if count >= capacity - slack]
                if size + modulus * slack < (quotient + 1) * capacity:
                    assert len(rich) <= quotient
                    assert size - sum(rich) >= remainder
                    gaps += remainder > 0
                checked += 1
    return checked, gaps


if __name__ == "__main__":
    eps = Fraction(1, 100)
    assert 4**8 > 9**5
    assert (6 - eps)**5 > (3 + eps)**8
    print("Exact fibre checks and positive gaps:", check_exact_fibres())
    print("Root pairs, rich windows, nonempty footprints:", check_footprints())
