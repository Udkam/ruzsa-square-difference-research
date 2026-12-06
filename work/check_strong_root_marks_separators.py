"""Check strong root marks and actual long-edge separators in I_64."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import isqrt

from check_first_square_capacity_increment import clique_search
from check_stable_thin_wing_square_cuts import exact_intervals, maximum_matching


def decode(mask, width):
    return {point for point in range(width) if mask & (1 << point)}


def marked(points, root, size, capacity):
    cells = Counter(point % (root * root) for point in points)
    return Fraction(sum(count * count for count in cells.values()), size * capacity)


def square_edge(left, right):
    distance = abs(left - right)
    return distance > 0 and isqrt(distance) ** 2 == distance


def components(left, right, edges):
    neighbours = {point: set() for point in left | right}
    for point, targets in edges.items():
        for target in targets:
            neighbours[point].add(target)
            neighbours[target].add(point)
    unused = left | right
    pieces = []
    while unused:
        first = min(unused)
        stack = [first]
        piece = {first}
        unused.remove(first)
        while stack:
            fresh = neighbours[stack.pop()] & unused
            unused.difference_update(fresh)
            piece.update(fresh)
            stack.extend(fresh)
        pieces.append((piece & left, piece & right))
    return pieces


def minimum_vertex_cover(left, edges):
    matching = maximum_matching(edges)
    reverse = {target: point for point, target in matching}
    matched_left = {point for point, _ in matching}
    seen_left = left - matched_left
    seen_right = set()
    pending = list(seen_left)
    while pending:
        point = pending.pop()
        for target in edges[point] - seen_right:
            if reverse.get(target) == point:
                continue
            seen_right.add(target)
            if target in reverse and reverse[target] not in seen_left:
                seen_left.add(reverse[target])
                pending.append(reverse[target])
    cover = (left - seen_left) | seen_right
    assert len(cover) == len(matching)
    assert all(point in cover or target in cover
               for point, targets in edges.items() for target in targets)
    return cover


def main():
    width = 64
    sizes, _ = exact_intervals(width)
    assert (sizes[2], sizes[4], sizes[8], sizes[16], sizes[64]) == (1, 2, 4, 7, 16)
    assert Fraction(sizes[16] ** 2, sizes[4] * sizes[64]) == Fraction(49, 32)
    _, cliques, exists = clique_search(width)
    whole = (1 << width) - 1
    size = sizes[width]
    assert not exists(whole, size + 1)
    threshold = Fraction(7, 10)
    roots = ((2, sizes[16]), (3, sizes[8]))

    def scores(points):
        return tuple(marked(points, root, size, capacity) for root, capacity in roots)

    def label(values):
        labels = tuple(root for (root, _), value in zip(roots, values) if value >= threshold)
        assert len(labels) < 2
        return labels[0] if labels else None

    expected = {
        16: (Fraction(11, 8), Counter({None: 4737, 2: 26, 3: 38})),
        15: (Fraction(573, 448), Counter({None: 90544, 2: 306, 3: 84})),
    }
    for count in (size, size - 1):
        peak, labels = Fraction(0), Counter()
        for mask in cliques(whole, count):
            values = scores(decode(mask, width))
            peak = max(peak, sum(values))
            labels[label(values)] += 1
        assert (peak, labels) == expected[count]
        print(f"{sum(labels.values())} legal {count}-point sets, maximum combined score {peak}")
    assert (lower_count_bound := Fraction(14, size) +
            Fraction(14 ** 2 * sizes[2], size * sizes[16] * sizes[8])) == Fraction(21, 16)
    assert lower_count_bound < expected[16][0] < 2 * threshold

    A = {1, 3, 8, 11, 16, 21, 23, 29, 35, 40, 43, 53, 55, 58, 61, 63}
    B = {0, 3, 6, 8, 13, 18, 21, 26, 40, 45, 48, 50, 53, 58, 60, 63}
    left, right = A - B, B - A
    edges = {point: {target for target in right if square_edge(point, target)} for point in left}
    pieces = components(left, right, edges)
    assert sorted((len(a), len(b)) for a, b in pieces) == [(1, 1)] * 3 + [(6, 6)]
    assert scores(A)[0] == scores(B)[1] == Fraction(3, 4)
    mixtures = Counter()
    for selection in product((0, 1), repeat=len(pieces)):
        points = (A & B).union(*(sides[choice] for sides, choice in zip(pieces, selection)))
        assert len(points) == size
        assert not any(square_edge(x, y) for x in points for y in points if x < y)
        mixtures[label(scores(points))] += 1
    assert mixtures == Counter({None: 12, 2: 1, 3: 3})
    print(f"{sum(mixtures.values())} exact component mixtures")

    checked = 0
    for block in (4, 8, 16, 32, 64):
        for cutoff in range(1, block + 1):
            long_edges = {point: {target for target in targets if abs(point - target) > cutoff}
                          for point, targets in edges.items()}
            long_cover = minimum_vertex_cover(left, long_edges)
            remaining = (left | right) - long_cover
            phase = min(range(block),
                        key=lambda shift: sum((point - shift) % block >= block - cutoff
                                              for point in remaining))
            guards = {point for point in remaining if (point - phase) % block >= block - cutoff}
            assert len(guards) <= len(left | right) * cutoff // block
            removed = long_cover | guards
            new_left, new_right = left - removed, right - removed
            new_edges = {point: edges[point] & new_right for point in new_left}
            new_pieces = components(new_left, new_right, new_edges)
            assert all(len({(point - phase) // block for point in a | b}) == 1
                       for a, b in new_pieces)
            smallest = len(A & B) + sum(min(len(a), len(b)) for a, b in new_pieces)
            largest = len(A & B) + sum(max(len(a), len(b)) for a, b in new_pieces)
            assert size - len(removed) <= smallest <= largest <= size
            checked += 1
    print(f"{checked} exact long-edge covers and physical block separators")


if __name__ == "__main__":
    main()
