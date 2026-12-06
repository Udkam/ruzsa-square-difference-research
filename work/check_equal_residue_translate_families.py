"""Check finite true square graphs used by the equal-residue translate argument."""

from collections import Counter
from functools import cache
from itertools import combinations
from math import isqrt


def is_square_distance(x, y):
    distance = abs(x - y)
    return distance > 0 and isqrt(distance) ** 2 == distance


def point_set(mask):
    result = set()
    while mask:
        bit = mask & -mask
        mask ^= bit
        result.add(bit.bit_length() - 1)
    return result


def largest_independent_set(limit):
    neighbours = [
        sum(1 << y for y in range(limit) if is_square_distance(x, y))
        for x in range(limit)
    ]

    @cache
    def solve(mask):
        if mask == 0:
            return 0
        pivot = max(point_set(mask), key=lambda x: (mask & neighbours[x]).bit_count())
        rest = mask ^ (1 << pivot)
        include = (1 << pivot) | solve(rest & ~neighbours[pivot])
        exclude = solve(rest)
        return max((include, exclude), key=int.bit_count)

    return solve


def match(left, right):
    adjacency = {x: [y for y in right if is_square_distance(x, y)] for x in left}
    partner = {}

    def augment(x, visited):
        for y in adjacency[x]:
            if y in visited:
                continue
            visited.add(y)
            if y not in partner or augment(partner[y], visited):
                partner[y] = x
                return True
        return False

    for x in left:
        augment(x, set())
    return partner


def table(points, modulus):
    return Counter(x % modulus for x in points)


def equalize(family, modulus):
    multiplicity = Counter(x for points in family for x in points)
    exclusive = [{x for x in points if multiplicity[x] == 1} for points in family]
    common = table(exclusive[0], modulus)
    for points in exclusive[1:]:
        common &= table(points, modulus)
    result = []
    for points in exclusive:
        remaining = common.copy()
        trimmed = set()
        for x in sorted(points):
            residue = x % modulus
            if remaining[residue] > 0:
                trimmed.add(x)
                remaining[residue] -= 1
        result.append(trimmed)
    return common, result


def main():
    solve = largest_independent_set(40)

    def witness(n):
        return point_set(solve((1 << n) - 1))

    def capacity(n):
        return len(witness(n))

    counts = Counter()
    for n in (*range(12, 25), 28, 32, 36, 40):
        exact = witness(n)
        for p in (1, 2, 3):
            modulus = p * p
            for k in range(2, 9):
                h = modulus * (k - 1)
                if h >= n:
                    continue
                seed = witness(n - h)
                shifts = [set(x + modulus * t for x in seed) for t in range(k)]
                clipped = [set(x + modulus * t for x in exact if x + modulus * t < n)
                           for t in range(k)]
                assert all(len(exact) - len(points) <= capacity(h) for points in clipped)
                common_table = table(seed, modulus)
                assert all(table(points, modulus) == common_table for points in shifts)
                counts["families"] += 1
                counts["exact plateau families"] += len(seed) == len(exact)
                gram = [[len(left & right) for right in shifts] for left in shifts]
                assert sum(gram[i][i] for i in range(k)) == k * len(seed)
                assert all(sum(row) <= len(seed) * capacity(k) for row in gram)
                assert sum(entry ** 2 for row in gram for entry in row) <= (
                    k * len(seed) ** 2 * capacity(k)
                )
                for x in range(n):
                    hits = [t for t, points in enumerate(shifts) if x in points]
                    assert len(hits) <= capacity(k)
                    assert all(not is_square_distance(s, t) for s, t in combinations(hits, 2))
                    counts["hit bounds"] += 1
                for i, left in enumerate(shifts):
                    for right in shifts[i + 1:]:
                        partner = match(left - right, right - left)
                        union = left | right
                        alpha = solve(sum(1 << x for x in union)).bit_count()
                        assert len(partner) == len(union) - alpha >= len(union) - len(exact)
                        counts["matching identities"] += 1
                overlap_total = sum(len(left & right) for left, right in combinations(shifts, 2))
                trimmed_table, trimmed = equalize(shifts, modulus)
                assert sum(map(len, trimmed)) == len(set().union(*trimmed))
                assert all(table(points, modulus) == trimmed_table for points in trimmed)
                assert len(seed) - sum(trimmed_table.values()) <= 2 * overlap_total
                for left, right in combinations(trimmed, 2):
                    partner = match(left, right)
                    deficit = len(exact) - len(left)
                    assert len(partner) >= len(right) - deficit
                    weights = {y: (5 * y + 3) % 8 for y in right}
                    cost = sum(max((w for y, w in weights.items() if is_square_distance(x, y)),
                                   default=0) for x in left)
                    assert sum(weights.values()) - cost <= 7 * deficit
                    counts["equalized weighted certificates"] += 1
                for left, right in combinations((shifts[0], shifts[k // 2], shifts[-1]), 2):
                    for start in range(-1, n + 1, 3):
                        for width in (1, h, n // 2, n + 1):
                            a = {x for x in left if start <= x < start + width}
                            b = {x for x in right if start <= x < start + width}
                            l1 = sum(abs(table(a, modulus)[r] - table(b, modulus)[r])
                                     for r in range(modulus))
                            assert l1 <= 2 * capacity(h)
                            counts["ordinary windows"] += 1
                            for d in {1, p}:
                                step = d * d
                                progression = {start + step * i for i in range(width)}
                                assert abs(len(left & progression) - len(right & progression)) <= (
                                    2 * capacity(h // step)
                                )
                                counts["square windows"] += 1
    for label, count in counts.items():
        print(f"{label}: {count}")


if __name__ == "__main__":
    main()
