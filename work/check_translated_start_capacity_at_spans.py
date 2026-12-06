"""Exact tests for the translated-start graph on real first-attainment widths."""

from functools import cache
from itertools import product
from math import isqrt

from check_first_square_capacity_increment import clique_search
from check_record_middle_digit_roots import capacities_from_ends, points


def square(value):
    return value > 0 and isqrt(value) ** 2 == value


def squarefree_part(value):
    return value // max(r ** 2 for r in range(1, isqrt(value) + 1) if value % (r ** 2) == 0)


def translated_capacity_factory(capacities):
    @cache
    def translated_capacity(shift, length):
        if length <= 0 or square(shift):
            return 0
        graph, _, accept = clique_search(length)
        graph[:] = [sum(1 << j for j in range(length) if i != j and not any(
                        square(difference) for difference in (abs(i - j), shift + abs(i - j),
                                                              abs(shift - abs(i - j)))))
                    for i in range(length)]
        return next(k for k in range(capacities[length], 0, -1) if accept((1 << length) - 1, k))

    return translated_capacity


def check_exact_local_windows(spans, capacities, translated_capacity):
    windows = slacks = 0
    for depth, span in enumerate(spans[1:], start=1):
        for rootsafe in range(1, 9):
            if any(square(near) for near in range(max(1, span - rootsafe), span + rootsafe + 1)):
                continue
            for next_span in spans[depth + 1:depth + 5]:
                if next_span - span > rootsafe:
                    break
                length = next_span - span + 1
                count = capacities[next_span + 1] - capacities[span]
                assert capacities[length] >= count
                for slack in range(length):
                    assert translated_capacity(span + slack, length - slack) == capacities[length - slack]
                    slacks += 1
                windows += 1
    return windows, slacks


def check_comparable_windows(spans, capacities, translated_capacity):
    proxy_checks = chain_checks = 0
    full_comparable = []
    strict_comparable = []
    for width in (span + 1 for span in spans[2:]):
        for span in spans[1:]:
            if span >= width:
                break
            length = width - span
            demand = capacities[width] - capacities[span]
            proxy = (capacities[width] + capacities[max(0, width - 2 * span)]) // 2
            geometric_chain = (width + span - 1) // span
            assert proxy >= demand and (geometric_chain - 1) * capacities[width] >= geometric_chain * demand
            proxy_checks += 1
            if not (span <= 2 * length and length <= 2 * span):
                continue
            actual = translated_capacity(span, length)
            free = min(squarefree_part(span), geometric_chain)
            assert actual <= proxy and free * actual <= (free - 1) * capacities[width]
            chain_checks += 1
            result = (width, span, length, demand, capacities[length], actual)
            if actual == capacities[length]:
                full_comparable.append(result)
            if actual < demand:
                strict_comparable.append(result)
    assert (23, 10, 13, 6, 6, 6) in full_comparable
    assert (21, 7, 14, 6, 6, 3) in strict_comparable
    assert (92, 47, 45, 10, 13, 8) in strict_comparable
    return proxy_checks, chain_checks, len(full_comparable), len(strict_comparable)


def check_shift_averaging(spans, capacities, clique_iterator, translated_capacity):
    windows = 0
    for span in spans[4:]:
        horizon = isqrt(span) + 1
        for length in (6, 9, 13):
            if 2 * length > span:
                continue
            template = points(next(clique_iterator((1 << length) - 1, capacities[length])))
            total_defect = all_pairs = 0
            for shift in range(span, span + horizon + 1):
                defects = sum(square(shift + y - x) for x, y in product(template, repeat=2))
                all_pairs += defects
                total_defect += capacities[length] - translated_capacity(shift, length)
            assert total_defect <= all_pairs
            windows += 1
    return windows


if __name__ == "__main__":
    adjacency, cliques, extendable = clique_search(97)
    capacities = capacities_from_ends(97, adjacency, extendable)
    spans = [width - 1 for width in range(1, len(capacities)) if capacities[width] > capacities[width - 1]]
    translated = translated_capacity_factory(capacities)
    print("true local inverse windows and exact full slack capacities", check_exact_local_windows(spans, capacities, translated))
    print("vacuous union proxies, chain comparisons, full comparable, strict comparable",
          check_comparable_windows(spans, capacities, translated))
    print("actual shift averaging windows", check_shift_averaging(spans, capacities, cliques, translated))
