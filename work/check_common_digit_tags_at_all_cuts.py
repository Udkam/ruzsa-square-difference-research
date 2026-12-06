"""Verify common-label square-freeness, overlap, and three-digit marginals."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations
from math import isqrt

from check_cut_information_exact_exchanges import check_record
from check_stable_thin_wing_square_cuts import exact_intervals


def symbol_code(label, width):
    return sum(2 * 4 ** i for i in range(width) if label >> i & 1)


def digit_length(n):
    length, power = 0, 1
    while power < n:
        power *= 4
        length += 1
    return length


def verify_square_free(points):
    checked = 0
    for left, right in combinations(sorted(points), 2):
        gap = right - left
        assert isqrt(gap) ** 2 != gap
        checked += 1
    return checked


def verify_cuts(tagged, width, length, core_end):
    labels = Counter(tagged.values())
    max_label = Fraction(max(labels.values()), len(tagged))
    overlap_checks = 0
    for t in range(length - width + 1):
        assert any(width <= cut <= core_end for cut in (t, t + width))
    for t in range(width, core_end + 1):
        cut = 4 ** t
        lower, upper = {}, {}
        for x, tag in tagged.items():
            quotient, residue = divmod(x, cut)
            assert lower.setdefault(residue, tag) == upper.setdefault(quotient, tag) == tag
        for grouping in (1, 2, 2 ** width):
            groups = defaultdict(list)
            for x, tag in tagged.items():
                groups[tag % grouping].append(x)
            contributions = []
            for group in groups.values():
                low = Counter(x % cut for x in group)
                high = Counter(x // cut for x in group)
                contributions.append(sum(
                    min(Fraction(1, len(tagged)),
                        Fraction(low[x % cut] * high[x // cut], len(group) * len(tagged)))
                    for x in group
                ))
            overlap = sum(contributions)
            assert overlap ** 2 <= max_label * len(groups)
            overlap_checks += 1
    return overlap_checks


def check_record_tags(n, capacity, host, width, slope_numerator):
    assert check_record(capacity, n, slope_numerator)
    length, base = digit_length(n), 4 ** width
    assert length >= 2 * width
    bins = defaultdict(list)
    for x in host:
        bins[x // 4 ** (length - width)].append(x)
    labels = [0] * 2 ** width
    tagged = {}
    for group in bins.values():
        tag = labels.index(min(labels))
        labels[tag] += len(group)
        for x in group:
            tagged[base * x + symbol_code(tag, width)] = tag
    assert max(tagged) < base * n and len(tagged) == capacity[n]
    assert Fraction(max(labels), len(tagged)) <= Fraction(1, len(labels)) + Fraction(
        max(map(len, bins.values())), len(tagged))
    return verify_square_free(tagged), verify_cuts(tagged, width, length + width, length)


def patterns(points, coordinates):
    return Counter(tuple(x // 4 ** i % 4 for i in coordinates) for x in points)


def check_hidden_three_digit_tags(n, host, width):
    length, base, tag_count = digit_length(n), 4 ** width, 2 ** width
    assert width % 2 == 0 and length >= width
    top_weight = base * 4 ** length
    encode = [symbol_code(z, width) for z in range(tag_count)]
    reflected = [z ^ (tag_count - 1) if z.bit_count() % 2 else z for z in range(tag_count)]
    tagged = {
        base * x + encode[z] + top_weight * encode[reflected[z]]: z
        for x in host for z in range(tag_count)
    }
    reference = [base * x + c1 + top_weight * c2 for x in host for c1 in encode for c2 in encode]
    assert len(tagged) == len(host) * tag_count
    mixed_checks = 0
    for order in (1, 2, 3):
        for coordinates in combinations(range(length + 2 * width), order):
            actual = patterns(tagged, coordinates)
            comparison = patterns(reference, coordinates)
            assert set(actual) == set(comparison)
            assert all(actual[key] * tag_count == comparison[key] for key in actual)
            mixed_checks += 1
    overlaps = verify_cuts(tagged, width, length + 2 * width, length + width)
    return verify_square_free(tagged), overlaps, mixed_checks


if __name__ == "__main__":
    capacities, hosts = exact_intervals(66)
    record_cases = ((21, 1, 2), (23, 1, 2), (43, 1, 1), (66, 2, 1))
    squares = overlaps = 0
    for n, width, slope_numerator in record_cases:
        a, b = check_record_tags(n, capacities, hosts[n], width, slope_numerator)
        squares += a
        overlaps += b
    a, b, mixed = check_hidden_three_digit_tags(66, hosts[66], 4)
    print(f"{squares + a} true integer square-difference checks")
    print(f"{overlaps + b} exact positive-overlap width checks across all central cuts")
    print(f"{mixed} exact joint digit marginals indistinguishable through order three")
