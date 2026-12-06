from collections import Counter
from functools import cache
from itertools import combinations
from math import isqrt


def square_edge(x, y):
    gap = abs(x - y)
    return gap > 0 and isqrt(gap) ** 2 == gap


def extremizer(n):
    blockers = []
    for x in range(n):
        blockers.append(sum(1 << y for y in range(n) if square_edge(x, y)))

    @cache
    def best(mask):
        if not mask:
            return ()
        bit = mask & -mask
        x = bit.bit_length() - 1
        remaining = mask ^ bit
        skip = best(remaining)
        take = (x,) + best(remaining & ~blockers[x])
        return max(skip, take, key=len)

    return best((1 << n) - 1)


def differences(host):
    return Counter(a - b for a in host for b in host)


def short_shapes(host, span):
    counts = Counter()
    for i, start in enumerate(host):
        tail = [x - start for x in host[i + 1:] if x - start <= span]
        for count in range(len(tail) + 1):
            counts.update((0,) + shape for shape in combinations(tail, count))
    return counts


def guards(host, candidate):
    return {x for x in host if any(x == y or square_edge(x, y) for y in candidate)}


def run(n):
    seed = extremizer(n)
    m = len(seed)
    u = (0, 1, 3)
    v = (0, 1, 6, 8, 10)
    left = {11 * x + y for x in u for y in v}
    right = {11 * x + 10 - y for x in u for y in v}
    p = 47
    span = p * p * n
    g = 3 * span + p
    a = sorted(g * label + p * p * point for label in left for point in seed)
    b = sorted(g * label + p * p * point for label in right for point in seed)
    candidate = [g + p * p * (n + point) for point in seed]
    assert len(a) == len(b) == 15 * m and sum(a) == sum(b)
    assert a[0] == b[0] and a[-1] == b[-1]
    assert b != a and b != [a[0] + a[-1] - x for x in reversed(a)]
    for host in (a, b, candidate):
        assert all(not square_edge(x, y) for x, y in combinations(host, 2))
    assert candidate[0] >= g + span and candidate[-1] < g + 2 * span
    assert not (set(candidate) & (set(a) | set(b)))
    assert differences(a) == differences(b)
    shapes = short_shapes(a, span)
    assert shapes == short_shapes(b, span)
    assert sum(shapes.values()) == 15 * (2 ** m - 1)
    assert a[0] + g in a and b[0] + g not in b
    assert not guards(b, candidate)
    cost = len(guards(a, candidate))
    assert cost >= 2 * m - len(extremizer(2 * n))
    if n == 3:
        assert (m, len(extremizer(2 * n)), cost) == (2, 3, 1)
    return sum(shapes.values()), cost


if __name__ == "__main__":
    results = [run(n) for n in range(2, 16)]
    print(f"Cases: {len(results)}")
    print(f"Anchored short-shape occurrences per host: {sum(k for k, _ in results)}")
    print(f"Cases with strictly different actual deletion costs: {sum(c > 0 for _, c in results)}")
