"""Check the finite 19-to-28 partial-phase exchange with true square edges."""

from functools import cache
from math import isqrt

from check_wide_exchange_paths import maximum_independent


def fourth_root(n):
    return isqrt(isqrt(n))


@cache
def capacity(n):
    return maximum_independent(range(n))


def patch_capacity(old, points, cutoff=None):
    """The entire host stays internally legal. Only crossing edges use the cutoff."""
    old = frozenset(old)
    points = frozenset(points)
    assert old.isdisjoint(points)
    positions = tuple(sorted(old | points))
    neighbors = []
    for i, x in enumerate(positions):
        mask = 0
        for j, y in enumerate(positions):
            diff = abs(x - y)
            root = isqrt(diff)
            if not diff or root**2 != diff:
                continue
            if cutoff is not None and ((x in old) != (y in old)) and root > cutoff:
                continue
            mask |= 1 << j
        neighbors.append(mask)

    @cache
    def best(mask):
        if not mask:
            return 0
        bit = mask & -mask
        rest = mask ^ bit
        return max(best(rest), 1 + best(rest & ~neighbors[bit.bit_length() - 1]))

    return best((1 << len(positions)) - 1)


if __name__ == "__main__":
    length = 19
    width = fourth_root(length**3)
    end = length + width
    assert (width, capacity(length), capacity(end)) == (9, 8, 10)
    optima = sorted(maximum_independent(range(length), all_optima=True))
    old_sets = [
        (0, 2, 5, 7, 10, 12, 15, 17),
        (0, 3, 5, 8, 10, 13, 15, 18),
        (1, 3, 6, 8, 11, 13, 16, 18),
    ]
    assert optima == old_sets
    shallow_expected = [[1, 0, 1, 1, 1], [1, 2, 1, 1, 0], [1, 1, 0, 1, 1]]
    full_expected = [[1, 0, 1, 1, 1], [1, 1, 1, 1, 0], [1, 1, 0, 1, 1]]
    for i, old in enumerate(optima):
        for c in range(5):
            host = set(range(c, end, 5))
            anchor = set(old) - host
            assert patch_capacity(anchor, host, 3) - len(old) == shallow_expected[i][c]
            assert patch_capacity(anchor, host, 4) - len(old) == full_expected[i][c]
            assert patch_capacity(anchor, host) == maximum_independent(set(old) | host)
            assert patch_capacity(anchor, host) - len(old) == full_expected[i][c]

    points = sorted(set(old_sets[1]) | {21, 26})
    all_square_edges = [(x, y) for x in points for y in points
                        if x < y and isqrt(y - x)**2 == y - x]
    assert all_square_edges == [(5, 21), (10, 26)]
    # This modulus distinguishes all square differences in the longer interval.
    universal_modulus = 5 * 13 * 29
    modular_squares = {r*r % universal_modulus for r in range(universal_modulus)}
    for d in range(1, end):
        assert (d in modular_squares) == (isqrt(d)**2 == d)
    print(f"D(19)=8, D(28)=10; optima={len(optima)}; phases checked={5*len(optima)}")
    print(f"shallow gains: {shallow_expected}; full gains: {full_expected}")
    print(f"relaxed 10-point layout and all its actual square edges: {points}, {all_square_edges}")
    print(f"all 27 differences correctly distinguished modulo {universal_modulus}")
