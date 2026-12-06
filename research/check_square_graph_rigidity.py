"""Exact finite checks for interval square graphs, using only the standard library."""

from collections import Counter
from math import isqrt


def square_graph(n):
    squares = {r * r for r in range(1, isqrt(n - 1) + 1)}
    return [tuple(y for y in range(n) if abs(x - y) in squares) for x in range(n)]


def count_isomorphisms(graph, left, right):
    """Refine both colorings with shared IDs, individualizing until they are discrete."""
    while True:
        def signatures(colors):
            return [(colors[x], tuple(sorted(colors[y] for y in neighbors)))
                    for x, neighbors in enumerate(graph)]

        first, second = signatures(left), signatures(right)
        if Counter(first) != Counter(second):
            return 0
        palette = {key: index for index, key in enumerate(dict.fromkeys(first))}
        prev_size = len(set(left))
        left = [palette[key] for key in first]
        right = [palette[key] for key in second]
        if len(palette) == prev_size:
            break
    classes = Counter(left)
    unresolved = [(count, color) for color, count in classes.items() if count > 1]
    if not unresolved:
        image = {color: x for x, color in enumerate(right)}
        return int(all({image[left[y]] for y in graph[x]} == set(graph[image[left[x]]])
                       for x in range(len(graph))))
    _, color = min(unresolved)
    marker = len(classes)
    anchored = left.copy()
    anchored[left.index(color)] = marker
    count = 0
    for x, old in enumerate(right):
        if old == color:
            candidate = right.copy()
            candidate[x] = marker
            count += count_isomorphisms(graph, anchored, candidate)
    return count


def check_terminal_shift(n, k):
    boundary = n - k
    image = [x + 3 * (x >= boundary) for x in range(n)]
    measured = 0
    for x, neighbors in enumerate(square_graph(n)):
        for y in neighbors:
            if y > x:
                d = image[y] - image[x]
                measured += isqrt(d) ** 2 != d
    expected = sum(max(0, min(boundary, n - r*r) - max(0, boundary - r*r))
                   for r in range(2, isqrt(n - 1) + 1))
    assert measured == expected, (n, k, measured, expected)
    return measured


def check_eight_squares(limit):
    # Signed roots make the recursion independent of Jacobi's divisor formula.
    counts = [1] + [0] * limit
    for _ in range(8):
        previous = counts
        counts = [previous[d] + 2 * sum(previous[d - r*r]
                                        for r in range(1, isqrt(d) + 1))
                  for d in range(limit + 1)]
    for d in range(1, limit + 1):
        exact = 16 * sum((-1)**(d + a) * a**3 for a in range(1, d + 1) if d % a == 0)
        assert counts[d] == exact, (d, counts[d], exact)


if __name__ == "__main__":
    widths = [*range(2, 81), 100, 128, 169, 225]
    exceptions = {}
    for n in widths:
        total = count_isomorphisms(square_graph(n), [0] * n, [0] * n)
        assert total >= 2
        if total != 2:
            exceptions[n] = total
    assert exceptions == {5: 10, 6: 4}, exceptions
    check_eight_squares(256)
    for n in widths:
        if n < 7:
            continue
        active = [x for x in range(n) if x == 0 or isqrt(x) ** 2 != x]
        image = {x: 4 * x if x else 1 for x in active}
        for x in active:
            for y in active:
                if y <= x or isqrt(y - x) ** 2 != y - x:
                    continue
                d = image[y] - image[x]
                assert d > 0 and isqrt(d) ** 2 == d
    shifts = {(n, k): check_terminal_shift(n, k)
              for n in [25, 64, 100, 225] for k in [1, n // 8, n // 4]}
    print(f"Automorphism counts other than 2 on {len(widths)} widths: {exceptions}")
    print("Jacobi eight-square counts agree on integers 1 through 256.")
    print("The isolated endpoint construction preserves every remaining square edge.")
    print(f"Crossing-edge counts for terminal shifts: {shifts}")
