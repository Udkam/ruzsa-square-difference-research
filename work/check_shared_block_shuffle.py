"""Check shared block permutations and the square-window edge accounting exactly."""

from collections import Counter
from functools import cache
from itertools import combinations, permutations
from math import factorial, isqrt
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "research"))
from square_block_experiment import extremizers


def square_graph(n):
    return [
        sum(
            1 << y
            for y in range(n)
            if x != y and isqrt(abs(x - y)) ** 2 == abs(x - y)
        )
        for x in range(n)
    ]


def independence(graph):
    @cache
    def size(mask):
        if not mask:
            return 0
        bit = mask & -mask
        vertex = bit.bit_length() - 1
        return max(
            size(mask ^ bit),
            1 + size(mask & ~bit & ~graph[vertex]),
        )

    return size


def check_permutations():
    width, slots = 4, 7
    seed = extremizers(width * slots)[0]
    high_alpha = independence(square_graph(slots))
    true_alpha = independence(square_graph(slots * width))
    columns = [
        [x // width for x in seed if x % width == v] for v in range(width)
    ]
    hist = Counter()
    for order in permutations(range(slots)):
        images = [sum(1 << order[u] for u in rows) for rows in columns]
        column_bound = sum(high_alpha(mask) for mask in images)
        physical = sum(1 << (width * order[x // width] + x % width) for x in seed)
        repaired = true_alpha(physical)
        assert repaired <= column_bound <= len(seed)
        hist[(repaired, column_bound)] += 1
    assert sum(hist.values()) == factorial(slots)
    print("I_28 exact peak:", seed)
    print("5040 shared permutations, counts by (actual capacity, column bound):",
          sorted(hist.items()))


def check_window_counts():
    n = 14
    graph = square_graph(n)
    checked = 0
    for length in range(1, n + 1):
        local_alpha = independence(square_graph(length))((1 << length) - 1)
        root_bound = isqrt(n // length)
        all_edges = {
            (x, y) for x, y in combinations(range(n), 2) if graph[x] & (1 << y)
        }
        blocks_by_q = []
        multiplicity = Counter()
        for q in range(1, root_bound + 1):
            q2 = q * q
            blocks = []
            for residue in range(q2):
                row = list(range(residue, n, q2))
                blocks.extend(row[i:i+length] for i in range(0, len(row), length))
            assert len(blocks) * length <= 2 * n
            within = [edge for block in blocks for edge in combinations(block, 2)
                      if edge in all_edges]
            multiplicity.update(within)
            blocks_by_q.append((len(blocks), [((1 << x) | (1 << y)) for x, y in within]))
        assert all(count <= isqrt(length) for count in multiplicity.values())
        for mask in range(1 << n):
            for num_blocks, edges in blocks_by_q:
                edge_count = sum(mask & pair == pair for pair in edges)
                assert edge_count >= mask.bit_count() - num_blocks * local_alpha
                checked += 1
    print("Exact window/graph inequalities:", checked)


if __name__ == "__main__":
    check_permutations()
    check_window_counts()

