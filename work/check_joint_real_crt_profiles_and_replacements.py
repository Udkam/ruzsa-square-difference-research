"""Verify real insertion constraints and a joint CRT histogram fixture."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import isqrt

from check_stable_thin_wing_square_cuts import exact_intervals


def is_legal(points):
    return all(isqrt(y - x) ** 2 != y - x for x, y in combinations(sorted(points), 2))


def squares(modulus):
    return {x * x % modulus for x in range(modulus)}


def replacement_test(n, capacity, hosts, guard, cells):
    background = hosts[n]
    permitted = squares(guard)
    assert all((a[3] - b[3]) % guard not in permitted and (b[3] - a[3]) % guard not in permitted
               for a, b in combinations(cells, 2))
    inserted_target = sum(capacity[len(window) // (period * guard)]
                          for window, period, residue, label in cells)
    guards = {}
    sum_without_union = 0
    for x in background:
        eligible_sets = []
        for window, period, residue, label in cells:
            directions = []
            if x <= window[-1]:
                directions.append(1)
            if x >= window[0]:
                directions.append(-1)
            for sign in directions:
                if (sign * (residue - x)) % period in squares(period):
                    eligible_sets.append({(x - label + sign * value) % guard for value in permitted})
        guards[x] = set().union(*eligible_sets)
        sum_without_union += sum(map(len, eligible_sets))

    casualties = []
    for phase in range(guard):
        inserted = set()
        for window, period, residue, label in cells:
            positions = [v for v in window if v % period == residue
                         and v % guard == (phase + label) % guard]
            seed = hosts[len(window) // (period * guard)]
            inserted.update(positions[j] for j in seed)
        assert len(inserted) == inserted_target and is_legal(inserted)
        removed = {x for x in background if phase in guards[x]}
        assert not ((background - removed) & inserted)
        repaired = (background - removed) | inserted
        assert is_legal(repaired) and len(repaired) <= capacity[n]
        casualties.append(len(removed))
    assert inserted_target <= min(casualties)
    mass = sum(map(len, guards.values()))
    assert sum(casualties) == mass <= sum_without_union
    return len(casualties), mass < sum_without_union


def combine(a, m, b, n):
    return a + m * ((b - a) * pow(m, -1, n) % n)


def joint_histogram_fixture():
    seed = {0, 2, 5, 8}
    modulus, separator, guard = 36, 25, 49
    period = modulus * separator * guard
    n = 18 * period
    weights = {(0, 1): Fraction(1, 2), (0, 5): Fraction(1, 4), (1, 4): Fraction(1, 4)}
    old = {sum(digit * 4 ** i for i, digit in enumerate(word))
           for word in product((0, 2), repeat=5)}
    assert is_legal(old)
    forbidden = squares(guard) | {(-x) % guard for x in squares(guard)}
    phase = min(range(guard), key=lambda a: sum((x - a) % guard in forbidden for x in old))
    removed = {x for x in old if (x - phase) % guard in forbidden}
    assert len(removed) * guard <= len(old) * len(forbidden)
    inserted = set()
    for ((bin_index, residue), weight), label in zip(weights.items(), (0, 5, 10)):
        a = combine(residue, modulus, label, separator)
        b = combine(a, modulus * separator, phase, guard)
        start = bin_index * (n // 2)
        first = start + (b - start) % period
        inserted.update(first + period * j for j in sorted(seed)[:int(8 * weight)])

    assert len(inserted) == 8 and is_legal(inserted)
    assert not ((old - removed) & inserted)
    assert is_legal((old - removed) | inserted)
    table = Counter((2 * x // n, x % 6) for x in inserted)
    assert {cell: Fraction(count, 8) for cell, count in table.items()} == weights
    rational_tests = 0
    for x in inserted:
        for a in (1, 2, 5, 7):
            for b, r in ((1, 2), (2, 3), (3, 2)):
                offset = Fraction(1, 7)
                full = Fraction(a * x, b) + offset
                reduced = Fraction(a * (x % (b * r)), b) + offset
                assert (full.numerator // full.denominator) % r == (reduced.numerator // reduced.denominator) % r
                rational_tests += 1
    return len(inserted), rational_tests


if __name__ == "__main__":
    capacity, hosts = exact_intervals(66)
    cases = (
        (21, 4, ((range(0, 8), 1, 0, 0), (range(12, 21), 1, 0, 2))),
        (43, 4, ((range(0, 16), 1, 0, 0), (range(24, 43), 1, 0, 2))),
        (66, 9, ((range(0, 42), 1, 0, 0), (range(19, 66), 1, 0, 3),
                 (range(0, 66), 4, 2, 6))),
    )
    phases = strict_unions = 0
    for n, guard, cells in cases:
        tested, strict = replacement_test(n, capacity, hosts, guard, cells)
        phases += tested
        strict_unions += strict
    point_count, rationals = joint_histogram_fixture()
    print(f"{phases} phase-by-phase exact-extremizer replacements; {strict_unions} strict union savings.")
    print(f"{point_count} true inserted points with exact joint cell weights; {rationals} rational-floor checks.")
