from collections import Counter
from itertools import combinations
from math import isqrt

from check_first_square_capacity_increment import clique_search


def square_edge(x, y):
    distance = abs(x - y)
    return distance > 0 and isqrt(distance) ** 2 == distance


def points(mask):
    return frozenset(i for i in range(mask.bit_length()) if mask >> i & 1)


def count_below(vertices, cut):
    return sum(x < cut for x in vertices)


def sliding_count(vertices, width, host_length):
    return max(
        sum(start <= x < start + width for x in vertices)
        for start in range(host_length - width + 1)
    )


def comparison_components(left, right):
    remaining = set(left ^ right)
    while remaining:
        component = {remaining.pop()}
        frontier = list(component)
        while frontier:
            point = frontier.pop()
            neighbours = {y for y in remaining if square_edge(point, y)}
            remaining.difference_update(neighbours)
            component.update(neighbours)
            frontier.extend(neighbours)
        yield component


def check_component_formula(maxima, capacities, length):
    by_cut = {
        cut: max(maxima, key=lambda vertices: count_below(vertices, cut))
        for cut in range(1, length)
    }
    checked = 0
    for left_cut, right_cut in combinations(by_cut, 2):
        left = by_cut[left_cut]
        right = by_cut[right_cut]
        first = count_below(left, left_cut)
        second = count_below(right, right_cut)
        result = set(left & right)
        ideal_loss = 0
        for component in comparison_components(left, right):
            a = left & component
            b = right & component
            assert len(a) == len(b)
            small_loss = count_below(a, left_cut) - count_below(b, left_cut)
            large_loss = count_below(b, right_cut) - count_below(a, right_cut)
            assert min(small_loss, large_loss) >= 0
            profile = [count_below(a, t) - count_below(b, t) for t in range(length + 1)]
            assert sum(profile) == sum(b) - sum(a)
            assert sum(map(abs, profile)) == sum(abs(x - y) for x, y in zip(sorted(a), sorted(b)))
            result.update(b if small_loss < large_loss else a)
            ideal_loss += min(small_loss, large_loss)
        assert frozenset(result) in maxima
        assert first + second - count_below(result, left_cut) - count_below(result, right_cut) == ideal_loss
        assert 2 * ideal_loss <= capacities[right_cut - left_cut]
        checked += 1
    return checked


def check_disjoint_square_gadgets():
    radix = 25
    letters = [5 * digit + offset for digit in range(5) for offset in (0, 2)]
    rows = [(a, a + 16 * radix, a + 49 * radix, a + 65 * radix) for a in letters]
    labels = {value: (row, index) for row, positions in enumerate(rows)
              for index, value in enumerate(positions)}
    for x, y in combinations(labels, 2):
        row_x, index_x = labels[x]
        row_y, index_y = labels[y]
        belongs_to_end = {0, 3}
        expect = row_x == row_y and ((index_x in belongs_to_end) != (index_y in belongs_to_end))
        assert square_edge(x, y) == expect
    first = 2 * radix
    second = 51 * radix
    count = len(letters)
    outcomes = Counter()
    for mask in range(1 << count):
        selected = set()
        for row, (left, centre_left, centre_right, right) in enumerate(rows):
            selected.update((left, right) if mask >> row & 1 else (centre_left, centre_right))
        m1, m2 = count_below(selected, first), count_below(selected, second)
        assert (count - m1) + (2 * count - m2) == count
        outcomes[m1, m2] += 1
    assert max(m1 for m1, _ in outcomes) == count
    assert max(m2 for _, m2 in outcomes) == 2 * count
    return 1 << count


if __name__ == "__main__":
    targets = {
        40: ((18, 38), (8, 12), Counter({(6, 11): 20, (6, 12): 12, (7, 11): 22,
                                      (7, 12): 6, (8, 11): 6})),
        53: ((13, 40), (6, 12), Counter({(5, 10): 2, (5, 11): 6, (5, 12): 2, (6, 11): 2})),
    }
    _, exact_sets, exists = clique_search(53)
    capacities = [0]
    paired_cuts = 0
    for length in range(1, 54):
        domain = (1 << length) - 1
        capacity = capacities[-1] + exists(domain, capacities[-1] + 1)
        capacities.append(capacity)
        if length <= 25 or length in targets:
            optima = {points(mask) for mask in exact_sets(domain, capacity)}
            paired_cuts += check_component_formula(optima, capacities, length)
        if length in targets:
            widths, m, expected = targets[length]
            histogram = Counter(tuple(sliding_count(c, w, length) for w in widths) for c in optima)
            assert tuple(capacities[w] for w in widths) == m
            assert histogram == expected and m not in histogram
            print(length, capacity, 'two sliding-window scores', sorted(histogram.items()))
        if length == 40:
            histogram = Counter((count_below(c, 3), count_below(c, 38)) for c in optima)
            assert histogram == {(1, 11): 32, (2, 11): 28, (1, 12): 6}
    print('Nested pairs checked:', paired_cuts, 'Square gadget configurations:', check_disjoint_square_gadgets())
