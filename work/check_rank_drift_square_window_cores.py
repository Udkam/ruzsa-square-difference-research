"""Verify exact-capacity rank drift and the first nonadjacent obstruction."""

from itertools import combinations, product
from math import isqrt

from check_first_square_capacity_increment import clique_search
from check_record_middle_digit_roots import capacities_from_ends, points


def square(value):
    return value > 0 and isqrt(value) ** 2 == value


def legal(values):
    return len(set(values)) == len(values) and all(not square(right - left)
        for left, right in combinations(sorted(values), 2))


def no_cross_edge(left, right, gap):
    return all(not square(gap + y - x) for x, y in product(left, right))


def nondecreasing_ranks(left, right):
    return all(x <= y for x, y in zip(left, right))


def check_exact_core(points_in_interval, n, s, count, capacity):
    blocks = [tuple(x - index * n for x in points_in_interval
                    if index * n <= x < (index + 1) * n) for index in range(count)]
    total = len(points_in_interval)
    core_size = total - (count - 1) * capacity
    assert core_size > 0
    drift = s - n + 1
    width = n - (count - 1) * drift
    spent = 0
    cores = []
    for index, block in enumerate(blocks):
        core = tuple(x - index * drift for x in block[spent:spent + core_size])
        assert len(core) == core_size and all(0 <= x < width for x in core)
        cores.append(core)
        spent += capacity - len(block)
        if index > 0:
            assert nondecreasing_ranks(cores[index - 1], cores[index])
    physical = tuple(index * (s + 1) + x for index, core in enumerate(cores) for x in core)
    assert set(physical).issubset(points_in_interval)
    assert legal(physical)
    return core_size


def check_three_row_obstruction():
    templates = [candidate for candidate in combinations(range(7), 3) if legal(candidate)]
    arcs = {(a, b) for a, b in product(templates, repeat=2)
            if nondecreasing_ranks(a, b) and no_cross_edge(a, b, 10)}
    paths = [(a, b, c) for a, b, c in product(templates, repeat=3)
             if (a, b) in arcs and (b, c) in arcs]
    assert (len(templates), len(arcs), len(paths)) == (5, 6, 8)
    assert all(any(20 + y - x == 25 for x, y in product(a, c)) for a, _, c in paths)
    assert legal(tuple(10 * index + x for index in range(3) for x in (0, 2)))
    return len(templates), len(arcs), len(paths)


def check_signed_guards(cliques, capacities):
    checked = 0
    mixed = 0
    for n in (5, 7, 9):
        window = (1 << (3 * n)) - 1
        for mask in cliques(window, capacities[3 * n]):
            layout = points(mask)
            blocks = [tuple(x - index * n for x in layout if index * n <= x < (index + 1) * n)
                      for index in range(3)]
            for widths in product((1, 4, 9, 16), repeat=2):
                shifts = [capacities[width] - len(block) for width, block in zip(widths, blocks)]
                ranks = (0, shifts[0], sum(shifts))
                start = max(1 - shift for shift in ranks)
                end = min(len(block) - shift for block, shift in zip(blocks, ranks))
                if start > end:
                    continue
                size = end - start + 1
                drifts = [width - n + 1 for width in widths]
                displacement = (0, drifts[0], sum(drifts))
                for rank in range(start, end + 1):
                    track = [block[rank + shift - 1] - offset
                             for block, shift, offset in zip(blocks, ranks, displacement)]
                    assert track == sorted(track)
                    assert track[-1] - track[0] >= n + 1 - sum(width + 1 for width in widths)
                for i, width in enumerate(widths):
                    assert capacities[width] <= len(blocks[i]) + len(blocks[i + 1]) - size
                checked += 1
                mixed += min(shifts) < 0 < max(shifts)
    assert mixed > 0
    return checked, mixed


if __name__ == "__main__":
    bound = 27
    adjacency, cliques, extendable = clique_search(bound)
    capacities = capacities_from_ends(bound, adjacency, extendable)
    assert (capacities[7], capacities[9], capacities[18], capacities[27]) == (3, 4, 8, 10)
    assert (capacities[22], capacities[23], capacities[25]) == (9, 10, 10)
    parameters = ((3, 4, 2), (4, 4, 2), (4, 4, 3), (7, 9, 3), (8, 9, 3), (9, 9, 2), (9, 9, 3))
    checked = 0
    for n, s, count in parameters:
        capacity = capacities[s]
        window = (1 << (count * n)) - 1
        for size in range((count - 1) * capacity + 1, capacities[count * n] + 1):
            for mask in cliques(window, size):
                check_exact_core(points(mask), n, s, count, capacity)
                checked += 1
    assert 26 - 22 == 4 and square(4)
    print("All checked nonempty exact-window cores:", checked)
    print("Width-seven templates, adjacent pairs, surviving adjacent triples:", check_three_row_obstruction())
    print("Signed guard menus, menus with both signs:", check_signed_guards(cliques, capacities))
