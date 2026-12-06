"""Enumerate all depth-two trees in the small example, using integer square roots."""

from functools import cache
from itertools import combinations, product
from math import isqrt


def square_distance(x, y):
    distance = abs(x - y)
    return distance > 0 and isqrt(distance) ** 2 == distance


def independent(vertices):
    return all(not square_distance(x, y) for x, y in combinations(vertices, 2))


def independence_number(values):
    vertices = sorted(values)
    neighbors = [
        sum(1 << j for j, y in enumerate(vertices) if square_distance(x, y))
        for x in vertices
    ]

    @cache
    def optimum(active):
        if not active:
            return 0
        chosen = active & -active
        index = chosen.bit_length() - 1
        without = active ^ chosen
        return max(optimum(without), 1 + optimum(without & ~neighbors[index]))

    return optimum((1 << len(vertices)) - 1)


def enumerate_trees(radix, rows):
    count = best = 0
    for root in rows:
        for children in product(rows, repeat=len(root)):
            physical = {x + radix * y for x, row in zip(root, children) for y in row}
            best = max(best, independence_number(physical))
            count += 1
    return count, best


if __name__ == "__main__":
    ordinary = {(0, 2), (1, 3)}
    augmented = ordinary | {
        tuple(sorted((*row, digit)))
        for row in ordinary
        for digit in range(7)
        if digit not in row and independent((*row, digit))
    }
    assert augmented - ordinary == {(0, 2, 5), (1, 3, 6)}
    small = enumerate_trees(7, ordinary), enumerate_trees(7, augmented)
    assert small == ((8, 3), (160, 7))
    print("radix 7: (number of trees, maximum independent code)", small)

    digits = [5 * j + i for j in range(5) for i in (0, 2)]
    for depth in range(1, 4):
        outputs = {0}
        for tail in product(digits, repeat=depth - 1):
            outputs.add(2 + sum(x * 25 ** i for i, x in enumerate(tail, 1)))
        assert len(outputs) == 1 + 10 ** (depth - 1) and independent(outputs)
        print("radix 25: depth and code size", depth, len(outputs))
