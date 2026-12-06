"""Compare the true square-gap graph with its row and column reconstructions."""

import sys
from collections import defaultdict
from itertools import combinations, product
from math import isqrt


def primes_three_mod_four(start, stop):
    first = start + (3 - start) % 4
    return [p for p in range(first, stop, 4)
            if all(p % d for d in range(3, isqrt(p) + 1, 2))]


def ordered_edge(left, right):
    return (left, right) if left < right else (right, left)


def direct_edges(rows, columns):
    cells = [(p * q, (p, q)) for p, q in product(rows, columns)]
    assert len(cells) == len({value for value, _ in cells})
    edges = set()
    for (left, a), (right, b) in combinations(cells, 2):
        gap = abs(left - right)
        if isqrt(gap) ** 2 == gap:
            edges.add(ordered_edge(a, b))
    return edges


def edges_from_rows(rows, columns, root_limit):
    """Use the unique eligible sign and smallest positive modular root per target row."""
    column_set = set(columns)
    edges = set()
    for p, q in product(rows, columns):
        value = p * q
        for r in rows:
            if r == p:
                continue
            assert 2 * root_limit < r and r % 4 == 3
            residue = value % r
            assert residue
            character = pow(residue, (r - 1) // 2, r)
            assert character in (1, r - 1)
            sign = 1 if character == 1 else -1
            root = pow(sign * residue % r, (r + 1) // 4, r)
            root = min(root, r - root)
            assert 0 < root and root * root % r == sign * residue % r
            if root <= root_limit:
                s, remainder = divmod(value - sign * root * root, r)
                assert remainder == 0
                if s in column_set:
                    edges.add(ordered_edge((p, q), (r, s)))
    return edges


def check_matchings(edges):
    row_maps, column_maps = defaultdict(dict), defaultdict(dict)
    for (p, q), (r, s) in edges:
        assert p != r and q != s, ((p, q), (r, s))
        for (a, b), (c, d) in (((p, q), (r, s)), ((r, s), (p, q))):
            assert b not in row_maps[a, c], ("row pair", a, c, b)
            assert a not in column_maps[b, d], ("column pair", b, d, a)
            row_maps[a, c][b] = d
            column_maps[b, d][a] = c
    return row_maps, column_maps


def find_row_path_disagreement(edges):
    """Find two paths with common first cell and final row but distinct final columns."""
    neighbors = defaultdict(list)
    for a, b in sorted(edges):
        neighbors[a].append(b)
        neighbors[b].append(a)
    for start in sorted(neighbors):
        paths = {}
        for middle in neighbors[start]:
            for end in neighbors[middle]:
                if end[0] == start[0]:
                    continue
                previous = paths.setdefault(end[0], (middle, end))
                if previous[1] != end:
                    assert previous[0][0] != middle[0]
                    return (start, *previous), (start, middle, end)
    return None


def describe_edge(edge):
    (p, q), (r, s) = sorted(edge, key=lambda cell: cell[0] * cell[1], reverse=True)
    return f"{p}*{q} - {r}*{s} = {isqrt(p*q - r*s)}^2"


def check_width(n):
    rows = primes_three_mod_four(10 * n, 11 * n)
    columns = primes_three_mod_four(13 * n, 14 * n)
    root_limit = isqrt(24 * n * n - 1)
    direct = direct_edges(rows, columns)
    row_edges = edges_from_rows(rows, columns, root_limit)
    column_edges = {ordered_edge((q, p), (s, r))
                    for (p, q), (r, s) in edges_from_rows(columns, rows, root_limit)}
    assert direct == row_edges, (n, "row reconstruction", direct ^ row_edges)
    assert direct == column_edges, (n, "column reconstruction", direct ^ column_edges)
    row_maps, column_maps = check_matchings(direct)
    print(f"n={n}: rows={len(rows)}, columns={len(columns)}, cells={len(rows) * len(columns)}, "
          f"edges={len(direct)}, nonempty row/column pairs={len(row_maps)//2}/{len(column_maps)//2}, "
          f"largest row/column matching={max(map(len, row_maps.values()), default=0)}/"
          f"{max(map(len, column_maps.values()), default=0)}")
    return direct


def main(widths):
    first_edge = None
    first_paths = None
    total_edges = 0
    for n in widths:
        edges = check_width(n)
        total_edges += len(edges)
        if edges and first_edge is None:
            first_edge = n, min(edges)
        if first_paths is None:
            paths = find_row_path_disagreement(edges)
            if paths is not None:
                first_paths = n, paths
    print(f"All three edge sets agreed across {len(widths)} widths ({total_edges} total edges).")
    if first_edge is not None:
        n, edge = first_edge
        print(f"First four-prime edge (n={n}): {describe_edge(edge)}")
    if first_paths is not None:
        n, paths = first_paths
        print(f"Two incompatible row paths (n={n}):")
        for start, middle, end in paths:
            print(f"  {start} -> {middle} -> {end}")
            print(f"  {describe_edge((start, middle))}; {describe_edge((middle, end))}")


if __name__ == "__main__":
    widths = [int(arg) for arg in sys.argv[1:]] if len(sys.argv) > 1 else [
        8, 12, 16, 32, 46, 64, 128, 256, 512, 768,
    ]
    if any(n <= 0 for n in widths):
        raise SystemExit("Every width n must be positive.")
    main(widths)
