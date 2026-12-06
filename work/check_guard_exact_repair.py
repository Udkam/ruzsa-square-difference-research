"""Exact finite square graphs for the guard-retention and nearest-maximum examples."""

from collections import Counter, deque
from functools import cache
from itertools import combinations
from math import isqrt
from random import Random


class SquareInterval:
    def __init__(self, length):
        self.length = length
        self.full = (1 << length) - 1
        self.edges = [sum(1 << b for b in range(length)
                          if a != b and isqrt(abs(a-b)) ** 2 == abs(a-b))
                      for a in range(length)]

        @cache
        def optimum(mask):
            if not mask:
                return 0
            bit = mask & -mask
            i = bit.bit_length() - 1
            rest = mask ^ bit
            return max(optimum(rest), 1 + optimum(rest & ~self.edges[i]))

        self.optimum = optimum

    def solutions(self, mask, size):
        if size == 0:
            yield 0
            return
        if not mask or self.optimum(mask) < size:
            return
        bit = mask & -mask
        i = bit.bit_length() - 1
        rest = mask ^ bit
        yield from self.solutions(rest, size)
        for smaller in self.solutions(rest & ~self.edges[i], size - 1):
            yield smaller | bit


def unpack(bits):
    return tuple(i for i in range(bits.bit_length()) if bits >> i & 1)


def verify_interval_example():
    graph = SquareInterval(46)
    seed = (2, 9, 14, 16, 19, 21, 24, 26, 29, 31, 36, 43)
    a = sum(1 << j for j in seed)
    assert graph.optimum(a) == 12
    assert graph.optimum(graph.full) == 13
    opt = list(graph.solutions(graph.full, 13))
    assert len(opt) == 214
    occurrences = [sum(e >> j & 1 for e in opt) for j in seed]
    assert occurrences == [56, 12, 14, 58, 3, 37, 37, 3, 58, 14, 12, 56]
    counts = Counter((a & e).bit_count() for e in opt)
    assert set(counts) == set(range(6))
    print("D(46)=13; exact-host intersection histogram:", dict(sorted(counts.items())))


def reachable(graph, a, e):
    u, v = a & ~e, e & ~a
    partner = {}

    def augment(left, seen):
        for right in unpack(graph.edges[left] & v):
            if right not in seen:
                seen.add(right)
                if right not in partner or augment(partner[right], seen):
                    partner[right] = left
                    return True
        return False

    for left in unpack(u):
        assert augment(left, set())
    starts = set(unpack(v)) - partner.keys()
    queue = deque(starts)
    visited = set(starts)
    inverse = {left: right for right, left in partner.items()}
    while queue:
        point = queue.popleft()
        if point in inverse:
            adjacent = {inverse[point]}
        else:
            adjacent = set(unpack(graph.edges[point] & u)) - {partner.get(point)}
        for other in adjacent - visited:
            visited.add(other)
            queue.append(other)
    return sum(1 << left for left in unpack(u) if left not in visited)


def verify_fixed_unions():
    total = 0
    for n in range(5, 15):
        graph = SquareInterval(n)
        m = graph.optimum(graph.full)
        opt = list(graph.solutions(graph.full, m))
        for a in graph.solutions(graph.full, m - 1):
            for e in opt:
                union = a | e
                supported = [f for f in opt if not f & ~union]
                can_keep = 0
                for f in supported:
                    can_keep |= a & f
                assert any((a & f) == can_keep for f in supported)
                assert (a & e) | reachable(graph, a, e) == can_keep
                total += 1
    print("fixed-union reachability compared with every exact repair:", total)


def verify_cycles():
    rng = Random(261126)
    for q in range(2, 26):
        m = 2 * q
        for _ in range(1000):
            roots = [rng.randrange(m ** 3, 2 * m ** 3 + 1) for _ in range(m)]
            prefix = [0]
            for u in roots:
                prefix.append(prefix[-1] + u * u)
            positions = prefix + [prefix[-1] - x for x in prefix[1:-1]]
            edges = {(i, j) for i, j in combinations(range(4 * q), 2)
                     if isqrt(abs(positions[i] - positions[j])) ** 2
                     == abs(positions[i] - positions[j])}
            expected = {(i, i + 1) for i in range(4 * q - 1)} | {(0, 4*q - 1)}
            if edges == expected and len(set(positions)) == 4*q:
                break
        else:
            raise AssertionError(("no cycle in finite search", q))
        seed = set(range(0, 2*q, 2)) | set(range(2*q + 1, 4*q - 1, 2))
        assert len(seed) == 2*q - 1 and not any(i in seed and j in seed for i, j in edges)
        assert min(len(seed - set(range(c, 4*q, 2))) for c in (0, 1)) == q - 1
    print("true induced integer cycles: 24, lengths 8 through 100")


if __name__ == "__main__":
    verify_interval_example()
    verify_fixed_unions()
    verify_cycles()
