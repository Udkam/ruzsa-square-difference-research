"""Exact finite checks for rare-old-configurations-and-contiguous-square-tail-pressure.md."""

from fractions import Fraction
from functools import cache
from itertools import combinations
from math import isqrt


def adjacent(x, y):
    gap = abs(x - y)
    return bool(gap) and isqrt(gap) ** 2 == gap


def independent_sets(points):
    if not points:
        yield ()
        return
    first, *rest = points
    yield from independent_sets(rest)
    for part in independent_sets([p for p in rest if not adjacent(p, first)]):
        yield (first, *part)


@cache
def partition(points, activity):
    if not points:
        return Fraction(1)
    first, *rest = points
    allowed = tuple(p for p in rest if not adjacent(first, p))
    return partition(tuple(rest), activity) + activity * partition(allowed, activity)


def tail_matching(old, tail, activity):
    old_weight = partition(old, activity)
    probability = expected_count = mean_extensions = Fraction(0)
    for sample in independent_sets(old):
        weight = activity ** len(sample) / old_weight
        free = tuple(y for y in tail if all(not adjacent(y, x) for x in sample))
        probability += weight * bool(free)
        expected_count += weight * len(free)
        mean_extensions += weight * partition(free, activity)
    ratio = partition(old + tail, activity) / old_weight
    assert mean_extensions == ratio
    assert probability * (partition(tail, activity) - 1) >= ratio - 1
    return probability, expected_count, ratio


def main():
    old = (0, 315)
    tail = (324, 484, 676, 1156, 2916, 24964)
    assert all(adjacent(x, y) for x in old for y in tail)
    assert all(not adjacent(x, y) for shore in (old, tail) for x, y in combinations(shore, 2))
    assert tail_matching(old, tail, Fraction(1)) == (
        Fraction(1, 4), Fraction(3, 2), Fraction(67, 4)
    )
    count = 0
    for activity in (Fraction(1, 2), Fraction(1), Fraction(2)):
        for n in range(1, 13):
            prefixes = (tuple(range(n)), tuple(i for i in range(n) if i % 4 != 2))
            for old in prefixes:
                previous = Fraction(1)
                for width in range(1, 6):
                    tail = tuple(range(n, n + width))
                    probability, expected, ratio = tail_matching(old, tail, activity)
                    assert previous <= ratio <= (1 + activity) * previous
                    if len(old) == n:
                        assert probability >= 1 / (1 + n * activity)
                    assert probability <= expected
                    previous = ratio
                    count += 1
    print(f"{count} exact weighted tail, one-step and complete-prefix checks passed.")
    print("True K(2,6): P(nonempty)=1/4; E|F|=3/2; pressure ratio=67/4.")


if __name__ == "__main__":
    main()
