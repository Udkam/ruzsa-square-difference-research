"""Verify true small-exchange stability and prime-square root-window counts."""

from bisect import bisect_left, bisect_right
from itertools import combinations
from math import isqrt
from random import Random


def legal(points):
    return all(isqrt(y - x) ** 2 != y - x for x, y in combinations(sorted(points), 2))


def exact_fixture():
    residues = [r for r in range(25) if r % 5 in (0, 2)]
    quotient_sets = (
        (0, 2), (0, 2), (1, 3), (1, 3), (0, 3),
        (0, 2), (1, 3), (1, 3), (0, 2), (0, 2),
    )
    assert all(legal(pair) for pair in quotient_sets)
    assert all(not legal(triple) for triple in combinations(range(4), 3))
    old = {r + 25 * i for r, pair in zip(residues, quotient_sets) for i in pair}
    outside = [x for x in range(100) if x % 5 not in (0, 2)]
    assert len(old) == 20 and legal(old)
    guards = {
        x: {y for y in old if isqrt(abs(x - y)) ** 2 == abs(x - y)}
        for x in outside
    }
    assert min(map(len, guards.values())) == 2
    for deleted in old:
        assert all(guard_set - {deleted} for guard_set in guards.values())
    larger = {
        0, 2, 5, 7, 10, 17, 24, 31, 37, 44, 50, 52, 55, 58, 63, 65, 70, 76,
        82, 84, 87, 89,
    }
    assert len(larger) == 22 and legal(larger) and larger - set(range(100)) == set()
    assert len(old - larger) >= 2
    return len(outside), len(old), len(larger)


def check_windows(prime, random):
    stride = prime * prime
    width = 400 * stride
    ambient = stride * width
    root_limit = isqrt(ambient)
    span = 12 * root_limit
    assert span < width
    by_residue = {}
    for root in range(1, root_limit + 1):
        by_residue.setdefault(root * root % stride, []).append(root * root)
    unit_residues = sorted({
        root * root % stride for root in range(1, stride) if root % prime
    })
    cases = 0
    for _ in range(300):
        x = random.randrange(ambient)
        residue = (x + random.choice(unit_residues)) % stride
        start = residue + stride * random.randrange(width - span)
        stop = start + stride * span
        right = (max(1, start - x), stop - x)
        left = (max(1, x - stop), x - start)
        hits = []
        for (lo, hi), sign in ((right, 1), (left, -1)):
            if lo <= hi:
                candidates = by_residue[sign * (residue - x) % stride]
                lo_index = bisect_left(candidates, lo)
                hi_index = bisect_right(candidates, hi)
                hits.extend((x + sign * v - start) // stride
                            for v in candidates[lo_index:hi_index])
        brute = {
            offset for offset in range(span + 1)
            if isqrt(abs(start + stride * offset - x)) ** 2
            == abs(start + stride * offset - x)
        }
        assert set(hits) == brute
        assert len(set(hits)) == len(hits) and len(hits) >= 2
        assert len(hits) <= 4 * (1 + root_limit // stride)
        cases += 1
    return cases


def main():
    outside, old, larger = exact_fixture()
    random = Random(625)
    windows = sum(check_windows(p, random) for p in (5, 13, 17))
    print(f"{windows} root windows verified by direct square tests")
    print(f"{outside} external targets in the exact fibre fixture, sizes {old} and {larger}")


if __name__ == "__main__":
    main()
