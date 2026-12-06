from collections import Counter
from fractions import Fraction
from itertools import product
from math import isqrt, prod

from check_stable_thin_wing_square_cuts import exact_intervals


def tilt_ratio(size, j, numerator, denominator, penalty):
    return Fraction(
        size ** denominator,
        1 << (numerator * j + denominator * penalty(j)),
    )


def support_check(sizes, indexes, numerator, denominator, penalty):
    ratios = {
        j: tilt_ratio(sizes[j], j, numerator, denominator, penalty)
        for j in indexes
    }
    center = max(indexes, key=ratios.__getitem__)
    checked = 0
    for k in range(1, min(center - indexes[0], indexes[-1] - center) + 1):
        left, right = center - k, center + k
        power_left = 2 * denominator * penalty(center)
        power_right = denominator * (penalty(left) + penalty(right))
        assert (
            (sizes[left] * sizes[right]) ** denominator * (1 << power_left)
            <= sizes[center] ** (2 * denominator) * (1 << power_right)
        )
        checked += 1
    return checked


def exact_dyadic_contacts():
    capacities, hosts = exact_intervals(64)
    sizes = {j: capacities[1 << j] for j in range(1, 7)}
    assert tuple(sizes.values()) == (1, 2, 4, 7, 10, 16)
    assert max(sizes, key=lambda j: tilt_ratio(sizes[j], j, 3, 5, lambda _: 0)) == 4
    assert [Fraction(sizes[4] ** 2, sizes[4 - k] * sizes[4 + k]) for k in (1, 2)] == [
        Fraction(49, 40), Fraction(49, 32)
    ]
    checked = 0
    for end in range(3, 7):
        for a, b in ((1, 3), (1, 2), (3, 5), (3, 4), (4, 5), (7, 8)):
            for magnitude in (0, 1, 2, 3):
                checked += support_check(
                    sizes, range(1, end + 1), a, b,
                    lambda j: isqrt(magnitude * magnitude * j),
                )
    return checked, capacities, hosts


def prescribed_integer_contacts():
    checked = 0
    for center in (20, 42, 75, 110, 180):
        distance = center // 3
        indexes = range(center - distance, center + distance + 1)
        penalty = lambda j: isqrt(j ** 3)
        sizes = {
            j: 1 << (center * center + 3 * j + penalty(j) - (j - center) ** 2)
            for j in indexes
        }
        checked += support_check(sizes, indexes, 3, 1, penalty)
    return checked


def prime_moments():
    moduli = (4, 9, 25, 49)
    period = prod(moduli)
    checked = 0
    for lengths in ((1, 1, 2, 3), (2, 3, 9, 13), (3, 4, 5, 6)):
        scale = [period // m for m in moduli]
        density = max(Fraction(h, m) for h, m in zip(lengths, moduli))
        values = [
            sum((m * (x % m < h) - h) * b
                for m, h, b in zip(moduli, lengths, scale))
            for x in range(period)
        ]
        for order in range(1, 7):
            exact = sum(value ** (2 * order) for value in values)
            factored = 0
            for flags in product((0, 1), repeat=len(moduli)):
                occurrences = prod(h if flag else m - h
                                   for flag, h, m in zip(flags, lengths, moduli))
                value = sum((m * flag - h) * b
                            for flag, m, h, b in zip(flags, moduli, lengths, scale))
                factored += occurrences * value ** (2 * order)
            assert exact == factored
            moment = Fraction(exact, period ** (2 * order + 1))
            td = len(moduli) * density
            assert moment <= (4 * order) ** (2 * order) * (td + td ** order)
            checked += 1
    return checked


def physical_occupancies(capacities, hosts):
    checked = 0
    for p in (3, 5, 7, 11):
        for seed_width in (12, 24, 36, 52):
            host = {p * p * x for x in hosts[seed_width]}
            middle = capacities[seed_width]
            for q in (3, 5, 7, 11):
                cells = Counter(x % (q * q) for x in host)
                u = Fraction(1, 4)
                mean = Fraction(sum(count ** 2 for count in cells.values()), len(host) * middle)
                if mean >= u:
                    heavy = [count for count in cells.values() if count >= u * middle / 2]
                    assert sum(heavy) >= u * len(host) / 2
                    assert len(heavy) <= 2 * len(host) / (u * middle)
                checked += 1
    return checked


if __name__ == "__main__":
    contacts, capacities, hosts = exact_dyadic_contacts()
    print(f"{contacts} genuine dyadic contact comparisons")
    print(f"{prescribed_integer_contacts()} exact comparisons on prescribed integer profiles")
    print(f"{prime_moments()} exact prime CRT moments")
    print(f"{physical_occupancies(capacities, hosts)} physical square-fibre occupancy checks")
