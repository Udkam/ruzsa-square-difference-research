"""Build a finite two-centre example and check every occupied pair."""

from itertools import combinations
from math import isqrt


def has_square_difference(points):
    return any(isqrt(y - x) ** 2 == y - x
               for x, y in combinations(sorted(points), 2) if x < y)


def main():
    full = (0, 2, 5, 7)
    centre = (1, 3, 6)
    patterns = [pattern for size in range(9) for pattern in combinations(range(8), size)
                if not has_square_difference(pattern)]
    assert max(map(len, patterns)) == 4
    assert [pattern for pattern in patterns if len(pattern) == 4] == [full]

    # A full window starts at 72; the three-point window starts at zero.
    support = set(centre) | {72 + b for b in full}
    roots = []
    for q in range(128, 185):
        starts = (q*q, 72 + q*q + q)
        new = {start + b for start in starts for b in full}
        assert len(new) == 8 and not (support & new)
        if has_square_difference(support | new):
            continue
        support.update(new)
        roots.append(q)

    assert roots == [128, 130, 135, 143, 152, 161, 168, 173]
    starts = sorted([0, 72] + [s for q in roots for s in (q*q, 72 + q*q + q)])
    assert all(right - left >= 8 for left, right in zip(starts, starts[1:]))
    counts = {s: len(support.intersection(range(s, s + 8))) for s in starts}
    assert counts[0] == 3 and all(counts[s] == 4 for s in starts if s)
    assert all(counts[0] + counts[q*q] == 7 for q in roots)
    assert all(counts[72] + counts[72 + q*q + q] == 8 for q in roots)
    assert 4 * len(starts) - len(support) == 1
    assert not has_square_difference(support)
    print(f"roots={roots}")
    print(f"windows={len(starts)}, points={len(support)}, last_point={max(support)}")
    print(f"checked_pairs={len(support) * (len(support)-1) // 2}, square_differences=0")
    print(f"square_gap_pairs_at_7={len(roots)}, intermediate_gap_pairs_at_8={len(roots)}, "
          "total_deficit=1")


if __name__ == "__main__":
    main()
