"""Direct integer square-edge checks for simultaneous exterior moves."""

from itertools import combinations
from math import isqrt

from check_wide_exchange_paths import maximum_independent


def square_distance(a, b):
    delta = abs(a - b)
    return delta > 0 and isqrt(delta) ** 2 == delta


def safe_dilation(width, indices):
    differences = {b - a for a, b in combinations(sorted(indices), 2)}
    for q in range(2 * width, 20000):
        if all(
            not square_distance(0, q * q * delta + offset)
            for delta in differences
            for offset in range(1 - width, width)
            if offset
        ):
            return q
    raise AssertionError("No dilation found in the finite search.")


def compatible(points):
    return all(not square_distance(a, b) for a, b in combinations(points, 2))


def allowed(old, target):
    return [y for y in target if all(not square_distance(y, x) for x in old)]


def check_cartesian(width, rows):
    q = safe_dilation(width, range(rows + 1))
    for (u, i), (v, j) in combinations(
        [(u, i) for i in range(rows + 1) for u in range(width)], 2
    ):
        physical_edge = square_distance(q * q * i + u, q * q * j + v)
        assert physical_edge == (
            (u == v and square_distance(i, j))
            or (i == j and square_distance(u, v))
        )
    seed = next(maximum_independent(range(1, rows - width + 2), True))
    for old in maximum_independent(range(width), True):
        layout = [q * q * (u + v) + u for u in range(width) for v in seed]
        assert compatible(layout)
        kept = allowed(old, layout)
        assert compatible([*old, *kept])
        assert len(kept) >= width * len(seed) - len(old) * isqrt(rows)
        for i in range(1, rows + 1):
            window = [q * q * i + u for u in old]
            assert all(
                {x for x in old if square_distance(y, x)}
                == ({y - q * q * i} if isqrt(i) ** 2 == i else set())
                for y in window
            )


def check_shared_cluster(width, roots):
    indices = [0, *(r * r for r in roots)]
    q = safe_dilation(width, indices)
    alpha = maximum_independent(indices[1:])
    for old in maximum_independent(range(width), True):
        sites = [q * q * index + u for index in indices for u in old]
        for u, v in combinations(old, 2):
            assert all(
                not square_distance(q * q * i + u, q * q * j + v)
                for i in indices for j in indices
            )
        if len(sites) <= 24:
            assert maximum_independent(sites) == len(old) * alpha
        for u in old:
            assert maximum_independent([q * q * i + u for i in indices]) == alpha
    return alpha


def check_cut_rank(width):
    q = safe_dilation(width, [0, 1, 4])
    old = next(maximum_independent(range(width), True))
    subsets = [
        {u for i, u in enumerate(old) if mask & (1 << i)}
        for mask in range(1 << len(old))
    ]
    signs = []
    for left in subsets:
        row = []
        for right in subsets:
            sites = [q * q + u for u in left] + [4 * q * q + u for u in right]
            assert compatible(sites)
            neighbours = {u for u in old if any(square_distance(u, y) for y in sites)}
            assert neighbours == left | right
            row.append((-1) ** len(neighbours))
        signs.append(row)
    for i, row in enumerate(signs):
        for j, col in enumerate(signs):
            assert sum(a * b for a, b in zip(row, col)) == (len(signs) if i == j else 0)
    return len(signs)


def check_contiguous():
    count = 0
    most = (1, 1, None)
    for length in range(4, 11):
        for old in maximum_independent(range(length), True):
            for width in (3, 4):
                for windows in (3, 5, 8):
                    blocks = [
                        range(length + width * i, length + width * (i + 1))
                        for i in range(windows)
                    ]
                    singles = sum(maximum_independent(allowed(old, b)) for b in blocks)
                    all_sites = [y for b in blocks for y in b]
                    combined = maximum_independent(allowed(old, all_sites))
                    assert combined <= singles
                    if combined * most[0] < singles * most[1]:
                        most = singles, combined, (length, old, width, windows)
                    count += 1
    return count, most


if __name__ == "__main__":
    for width, rows in [(4, 7), (5, 12), (7, 13), (9, 20)]:
        check_cartesian(width, rows)
    for width in (5, 7, 9):
        assert check_shared_cluster(width, [1, 2, 4, 8, 16, 32]) == 6
        assert check_shared_cluster(width, [153, 185, 697, 1530000, 1850000, 6970000]) == 2
    print("Cartesian rectangles: 4; two shared-cluster root families at 3 widths.")
    print("Orthogonal square-cost sign tables:", [check_cut_rank(w) for w in (6, 10, 16)])
    print("Contiguous host/window cases; largest overcount (sum, joint, data):", check_contiguous())
