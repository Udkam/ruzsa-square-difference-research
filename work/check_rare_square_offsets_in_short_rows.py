"""Compare direct row starts with the rational square-offset congruence."""

from collections import defaultdict
from math import gcd, isqrt


def nearest_square_offsets(start_gap):
    r = isqrt(start_gap)
    left = start_gap - r * r
    right = (r + 1) ** 2 - start_gap
    return tuple(offset for offset in (-left, right) if abs(offset) == min(left, right))


def square_corrections(u, v, numerator, denominator, span):
    assert gcd(numerator, denominator) == 1
    assert numerator >= denominator * u and span <= u // 8
    feasible = defaultdict(set)
    direct = set()
    for start in range(v):
        for end in range(start + 1, v):
            gap = end - start
            floor_difference = numerator * end // denominator - numerator * start // denominator
            for shift_difference in range(-span, span + 1):
                physical = floor_difference + shift_difference
                z = denominator * physical - numerator * gap
                assert abs(z - denominator * shift_difference) < denominator
                feasible[gap].add(z)
                for offset in nearest_square_offsets(physical):
                    magnitude = abs(offset)
                    if magnitude and isqrt(magnitude) ** 2 == magnitude:
                        direct.add((gap, z, offset))

    largest = numerator * v // denominator + span + 2
    roots = defaultdict(list)
    for r in range(1, isqrt(largest) + 3):
        roots[(denominator * r * r) % numerator].append(r)
    calculated = set()
    for z in range(-denominator * (span + 1), denominator * (span + 1) + 1):
        for e in range(1, 3 * (isqrt(isqrt(largest)) + 2) + 1):
            for offset in (-e * e, e * e):
                rhs = z + denominator * offset
                for r in roots[rhs % numerator]:
                    gap = (denominator * r * r - rhs) // numerator
                    if gap in feasible and z in feasible[gap]:
                        physical = (numerator * gap + z) // denominator
                        if offset in nearest_square_offsets(physical):
                            calculated.add((gap, z, offset))
    assert calculated == direct
    return len(feasible), len(direct), len({gap for gap, _, _ in direct})


if __name__ == "__main__":
    fixtures = (
        (36, 6, 36, 1, 0),
        (64, 8, 199, 3, 2),
        (64, 24, 64, 1, 0),
        (81, 39, 413, 5, 4),
        (100, 100, 101, 1, 0),
        (100, 100, 709, 7, 5),
        (121, 91, 1093, 9, 3),
    )
    counts = [square_corrections(*fixture) for fixture in fixtures]
    assert all(gaps > 0 and signed_cases >= rescued for gaps, signed_cases, rescued in counts)
    assert any(signed_cases == 0 for _, signed_cases, _ in counts)
    print("High gaps, square corrections with a fixed carry and sign, rescued gaps:")
    print(counts)
