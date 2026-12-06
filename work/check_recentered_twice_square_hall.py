"""Check recentered two- and three-place square charts on all true interval peaks."""

from collections import Counter
from fractions import Fraction
from functools import cache
from math import isqrt

from check_adaptive_square_entropy import extremizers


def twice_square_masks(points):
    def adjacent(x, y):
        gap = abs(x - y)
        return gap > 0 and gap == 2 * isqrt(gap // 2) ** 2

    return [sum(1 << j for j, y in enumerate(points) if adjacent(x, y)) for x in points]


def matching_sizes(masks):
    @cache
    def integral(remaining):
        if not remaining:
            return 0
        bit = remaining & -remaining
        rest = remaining ^ bit
        maximum = integral(rest)
        choices = masks[bit.bit_length() - 1] & rest
        while choices:
            partner = choices & -choices
            choices ^= partner
            maximum = max(maximum, 1 + integral(rest ^ partner))
        return maximum

    owner = {}

    def augment(left, seen):
        choices = masks[left]
        while choices:
            right = choices & -choices
            choices ^= right
            if right in seen:
                continue
            seen.add(right)
            if right not in owner or augment(owner[right], seen):
                owner[right] = left
                return True
        return False

    count = len(masks)
    double_matching = sum(augment(i, set()) for i in range(count))
    return integral((1 << count) - 1), count - double_matching


def check_prime_image():
    length, prime = 34, 11
    seed = sorted(extremizers(length))[0]
    representatives = {}
    for point in seed:
        representatives.setdefault(point % prime, point)
    points = sorted(prime * x for x in representatives.values())
    n = length * prime
    widths = {}
    checks = 0
    # Every nonempty window can be trimmed to its first and last occupied point.
    # Its occupancy stays fixed, and the bound D(ceil(width / prime)) only falls.
    for root in range(1, isqrt(n - 1) + 1):
        step = root**2
        fibres = {}
        for x in points:
            fibres.setdefault(x % step, []).append(x // step)
        for fibre in fibres.values():
            for i, x in enumerate(fibre):
                for j in range(i, len(fibre)):
                    width = fibre[j] - x + 1
                    if root % prime == 0:
                        bound = 1
                    else:
                        inner = (width + prime - 1) // prime
                        if inner not in widths:
                            widths[inner] = len(extremizers(inner)[0])
                        bound = widths[inner]
                    assert j - i + 1 <= bound
                    checks += 1
    print('I374 prime image: kept', len(points), 'of', len(seed),
          'inner maximum points, checked', checks, 'occupied hulls')


def main():
    # K = 2(2/3)^(3/4). Bounds and verdicts below use only rational arithmetic.
    k4 = Fraction(128, 27)
    low, high = Fraction(1475575, 10**6), Fraction(1475576, 10**6)
    assert low**4 < k4 < high**4 and high < Fraction(3, 2)
    for n, expected in [(34, (308, 307, 102)), (56, (226, 226, 62)),
                        (73, (12, 12, 12))]:
        peaks = sorted(extremizers(n))
        m = len(peaks[0])
        base4 = Fraction(m, 2)**4 * Fraction(3, n)**3
        counts = Counter()
        deterministic_pass, no_deficit = 0, 0
        for rank, points in enumerate(peaks, 1):
            masks = twice_square_masks(points)
            matched, deficit = matching_sizes(masks)
            counts[deficit] += 1
            no_deficit += deficit == 0
            passed = base4**m * k4**(m - 2 * matched) <= 1
            deterministic_pass += passed
            if n == 34 and rank == 74:
                assert points == (0, 3, 10, 13, 15, 18, 20, 23, 30, 33)
                assert (matched, deficit) == (2, 6) and not passed
                actual = {(x, y) for j, x in enumerate(points) for k, y in enumerate(points)
                          if j < k and masks[j] & (1 << k)}
                assert actual == {(0, 18), (10, 18), (13, 15), (15, 23), (15, 33), (18, 20)}
                assert base4**m * k4**8 * (2 - low)**8 < 1
            else:
                assert passed
        assert (len(peaks), deterministic_pass, no_deficit) == expected
        print(n, 'peaks', len(peaks), 'deterministic feasible', deterministic_pass,
              'random feasible', len(peaks), 'Hall deficits', sorted(counts.items()))

    odd = (0, 2, 5, 8, 13, 15, 20, 23, 26, 28, 34)
    assert odd in extremizers(35)
    assert matching_sizes(twice_square_masks(odd)) == (5, 0)
    print('I35: fractional saturation with odd cardinality', len(odd))
    check_prime_image()


if __name__ == '__main__':
    main()
