"""Exact matching profiles for two real length-13 square-free samples."""

from collections import Counter
from fractions import Fraction
from math import isqrt


WIDTH = 13
SHIFTS = range(13, 40)
SEED = sum(1 << x for x in (0, 2, 5, 7, 10, 12))


def independent(mask):
    return all(not (mask & (mask >> (r * r)))
               for r in range(1, isqrt(mask.bit_length()) + 1))


def cross_rows(shift):
    return tuple(
        sum(1 << y for y in range(WIDTH)
            if isqrt(shift + y - x) ** 2 == shift + y - x)
        for x in range(WIDTH)
    )


def matching(left, right, rows):
    partner = {}

    def augment(x, visited):
        candidates = rows[x] & right
        while candidates:
            bit = candidates & -candidates
            candidates ^= bit
            if bit in visited:
                continue
            visited.add(bit)
            if bit not in partner or augment(partner[bit], visited):
                partner[bit] = x
                return True
        return False

    size = 0
    while left:
        bit = left & -left
        left ^= bit
        size += augment(bit.bit_length() - 1, set())
    return size


def exact_expectation(counts, activity, partition):
    total = sum(k * number * activity ** size
                for (k, size), number in counts.items())
    return Fraction(total, partition ** 2)


def check():
    states = [mask for mask in range(1 << WIDTH) if independent(mask)]
    assert len(states) == 226
    assert [m for m in states if m.bit_count() >= 6] == [SEED]
    roomy = (0, 3, 5, 10, 17, 22, 24, 27, 29, 32, 34, 37)
    assert len(roomy) == 12 and independent(sum(1 << x for x in roomy))

    rows = [cross_rows(h) for h in SHIFTS]
    profile = [matching(SEED, SEED, graph) for graph in rows]
    assert profile == [
        4, 4, 2, 6, 2, 5, 2, 4, 4, 2, 5, 2, 6, 4,
        3, 4, 2, 4, 4, 2, 3, 3, 2, 6, 2, 3, 4,
    ]

    ordered_rows = [rows[j] for j in sorted(range(len(rows)), key=profile.__getitem__)]
    full_counts = Counter()
    seed_counts = Counter()
    for left in states:
        for right in states:
            cost = min(left.bit_count(), right.bit_count())
            for graph in ordered_rows:
                if cost == 0:
                    break
                cost = min(cost, matching(left, right, graph))
            size = left.bit_count() + right.bit_count()
            full_counts[cost, size] += 1
            if not ((left | right) & ~SEED):
                seed_counts[cost, size] += 1

    assert sum(full_counts.values()) == 226 ** 2
    assert sum(seed_counts.values()) == 64 ** 2
    for z, expected in ((1, Fraction(133, 25538)),
                        (10, Fraction(5306000000000, 11346327401761))):
        partition = sum(z ** mask.bit_count() for mask in states)
        assert exact_expectation(full_counts, z, partition) == expected
        print(f"full Gibbs, z={z}: {expected}")
    assert exact_expectation(seed_counts, 1, 64) == Fraction(23, 1024)
    print("fixed seed, Bernoulli one-half: 23/1024")
    print(f"exact extremizer, all {len(profile)} shifts: minimum {min(profile)}")


if __name__ == "__main__":
    check()
