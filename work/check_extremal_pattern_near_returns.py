"""Finite checks for near returns of a genuine square-difference extremizer."""

from collections import deque
from functools import cache, reduce
from math import gcd, isqrt


def squarefree_kernel(k):
    return next(d for d in range(1, k + 1) if isqrt(d * k) ** 2 == d * k)


@cache
def signed_path(times, carry=1):
    span = times[-1]
    common = reduce(gcd, times)
    target = common * squarefree_kernel(carry * common)
    assert isqrt(carry * target) ** 2 == carry * target
    goal = target % span
    queue = deque([0])
    parents = {0: None}
    while goal not in parents:
        previous = queue.popleft()
        for time in times[1:]:
            for step in (time, -time):
                current = (previous + step) % span
                if current not in parents:
                    parents[current] = (previous, step)
                    queue.append(current)
    steps = []
    current = goal
    while current:
        current, step = parents[current]
        steps.append(step)
    assert len(steps) * common * (len(times) - 1) < 3 * span
    extra, remainder = divmod(target - sum(steps), span)
    assert remainder == 0
    steps.extend([span if extra > 0 else -span] * abs(extra))
    assert (len(steps) * span - target) * common * (len(times) - 1) <= 6 * span**2
    if carry == 1:
        assert len(steps) * (len(times) - 1) <= 7 * span
    positive = [x for x in steps if x > 0]
    negative = [x for x in steps if x < 0]
    ordered = []
    position = 0
    while positive or negative:
        if position < 0 or (position <= target and positive):
            step = positive.pop()
        else:
            step = negative.pop()
        ordered.append(step)
        position += step
        assert -span <= position <= target + span
    assert position == target
    return target, tuple(ordered)


@cache
def independent(width):
    if width == 0:
        return (0,)
    old = independent(width - 1)
    top = width - 1
    neighbors = sum(1 << (top - r * r) for r in range(1, isqrt(top) + 1))
    return old + tuple(a | (1 << top) for a in old if not a & neighbors)


def main():
    menus = 0
    for h in range(1, 14):
        for interior in range(1 << (h - 1)):
            times = (0, *(i for i in range(1, h) if interior >> (i - 1) & 1), h)
            for carry in (1, 2, 4, 6):
                signed_path(times, carry)
                menus += 1

    windows = 0
    positive_central_tests = 0
    for n in range(3, 14):
        span = 4
        maximum = max(a.bit_count() for a in independent(n))
        for a in independent(n):
            if a.bit_count() != maximum:
                continue
            for b in independent(n + span):
                missing = [maximum - (a & (b >> t)).bit_count() for t in range(span + 1)]
                for budget in set(missing):
                    good = [i for i, loss in enumerate(missing) if loss <= budget]
                    if len(good) < 2:
                        continue
                    times = tuple(t - good[0] for t in good)
                    h = times[-1]
                    for t in times:
                        mask = (1 << max(0, n - t)) - 1
                        variation = ((a ^ (a >> t)) & mask).bit_count()
                        assert variation <= 4 * budget
                    d, path = signed_path(times)
                    central = sum(1 << x for x in range(h, n - d - h))
                    total = ((a ^ (a >> d)) & central).bit_count()
                    occupied = (a & central).bit_count()
                    assert 4 * budget * len(path) >= total >= occupied
                    assert (len(good) - 1) * occupied <= 28 * budget * h
                    positive_central_tests += occupied > 0
                    windows += 1
    pooled = 0
    for n in range(4, 14):
        optimum = max(a.bit_count() for a in independent(n))
        seeds = [a for a in independent(n) if a.bit_count() == optimum]
        for a in seeds:
            for high in seeds:
                times = [t for t in range(n) if high >> t & 1]
                for carry in (1, 2, 3, 4, 6):
                    # Each example embeds an entire legal row. Other rows can intersect it.
                    b = a << (carry * times[len(times) // 2])
                    absent = {t: optimum - (a & (b >> (carry * t))).bit_count() for t in times}
                    for budget in set(absent.values()):
                        good = [t for t in times if absent[t] <= budget]
                        for width in (3, 5, 8):
                            diffs = tuple(sorted({y - x for x in good for y in good
                                                  if x <= y and x // width == y // width}))
                            if len(diffs) < 2:
                                continue
                            for s in diffs:
                                step = carry * s
                                mask = (1 << max(0, n - step)) - 1
                                assert ((a ^ (a >> step)) & mask).bit_count() <= 4 * budget
                            target, path = signed_path(diffs, carry)
                            d = carry * target
                            margin = carry * diffs[-1]
                            central = sum(1 << x for x in range(margin, n - d - margin))
                            total = ((a ^ (a >> d)) & central).bit_count()
                            assert 4 * budget * len(path) >= total >= (a & central).bit_count()
                            pooled += 1
    print(f"{menus} arithmetic menus with carries, {windows} nontrivial return menus, "
          f"{positive_central_tests} positive central-mass tests, "
          f"{pooled} pooled-bin comparisons for two exact seeds passed")


if __name__ == '__main__':
    main()
