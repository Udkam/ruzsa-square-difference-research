"""Check genuine old edges and the common-neighbour calibration bounds."""

from collections import Counter
from itertools import combinations
from math import isqrt


def divisor_count(value):
    return sum(1 + (d * d != value) for d in range(1, isqrt(value) + 1) if value % d == 0)


def root_table(left, right, width):
    table = {}
    for x in left:
        for y in right:
            low = isqrt(y - x - width) + 1
            high = isqrt(y - x + width - 1)
            assert high - low < 1
            if low == high:
                table[x, y] = low
    return table


def check_table(left, right, width, table):
    checks = 0
    order = (left, right)
    for shift in range(12):
        x_new = {x: x + ((shift + 1) * i % 9) - 4 for i, x in enumerate(order[0])}
        y_new = {y: y + ((shift + 2) * i % 11) - 5 for i, y in enumerate(order[1])}
        if shift == 0:
            x_new = dict.fromkeys(left, 0)
        for tolerance in range(5):
            kept = {(x, y): root for (x, y), root in table.items()
                    if abs(y_new[y] - x_new[x] - root * root) <= tolerance}
            for y, z in combinations(right, 2):
                if z - y <= 2 * width:
                    continue
                counts = Counter((kept[x, y], kept[x, z]) for x in left
                                 if (x, y) in kept and (x, z) in kept)
                squared_gaps = Counter()
                for (r, s), occurrences in counts.items():
                    gap = s * s - r * r
                    assert gap > 0 and abs(gap - (y_new[z] - y_new[y])) <= 2 * tolerance
                    assert occurrences <= 2 * width + 1
                    if len(set(x_new.values())) == len(left):
                        assert occurrences <= 2 * tolerance + 1
                    squared_gaps[gap] += 1
                assert len(squared_gaps) <= 4 * tolerance + 1
                assert all(count <= divisor_count(gap) for gap, count in squared_gaps.items())
                checks += 1
    return checks


if __name__ == "__main__":
    host = (2, 5, 7, 10, 12, 15, 22, 29, 36, 42, 49, 55, 57, 60, 63,
            68, 70, 75, 81, 87, 89, 92, 94)
    left, right, width = host[:9], host[-9:], 4
    table = root_table(left, right, width)
    rectangles = []
    for row in combinations(left, 2):
        for col in combinations(right, 2):
            if col[1] - col[0] <= 2 * width or any((x, y) not in table for x in row for y in col):
                continue
            residuals = [[y - x - table[x, y] ** 2 for y in col] for x in row]
            mixed = residuals[0][0] - residuals[0][1] - residuals[1][0] + residuals[1][1]
            if mixed != 0:
                rectangles.append((row, col, residuals, mixed))
    assert rectangles
    print("Near-square edges, calibrated common-neighbour checks:", len(table),
          check_table(left, right, width, table))
    print("Actual residual rectangle and alternating sum:", rectangles[0])
