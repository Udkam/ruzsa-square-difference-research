"""Verify pure and fractional low-degree gaps on all exact old integer sets."""

from collections import Counter
from itertools import combinations
from math import isqrt

from check_wide_exchange_paths import conflict, maximum_independent


def degrees(old, outside):
    return tuple(sum(conflict(x, y) for x in old) for y in outside)


def verify(length, outside, expected_size, expected_count):
    width = isqrt(isqrt(length**3))
    assert all(length <= y < length + width for y in outside)
    assert all(not conflict(x, y) for x, y in combinations(outside, 2))
    optima = list(maximum_independent(range(length), all_optima=True))
    assert len(optima) == expected_count
    assert all(len(old) == expected_size for old in optima)
    counts = Counter(degrees(old, outside) for old in optima)
    assert min(sum(v) for v in counts) == 1
    assert min(max(v) for v in counts) == 1
    unit_witnesses = []
    for j in range(len(outside)):
        unit = tuple(int(i == j) for i in range(len(outside)))
        unit_witnesses.append(next(old for old in optima if degrees(old, outside) == unit))
    print(f"L={length}, H={width}, D={expected_size}, optima={expected_count}, outside={outside}")
    print(f"pure optimum 1; fractional optimum 1/{len(outside)}; unit witnesses: {unit_witnesses}")
    return counts


if __name__ == "__main__":
    assert verify(17, (22, 24), 7, 8) == {
        (0, 1): 1, (1, 0): 2, (1, 1): 2, (1, 2): 2, (2, 1): 1,
    }
    verify(62, (68, 74, 76, 79), 16, 961)
