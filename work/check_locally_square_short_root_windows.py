"""Compare signed root windows with direct short corrections on genuine sets."""

from itertools import combinations
from math import isqrt

from check_ordered_modular_mixing import legal_digits, unit_squares
from check_sunflower_square_shifts import maximum_matching_size


def check_fixture(n, a, b, moduli, phase, separation):
    modulus, squares = unit_squares(moduli)
    assert modulus * modulus <= n
    for family in (a, b):
        assert all(0 <= x < n for x in family)
        assert all(isqrt(abs(x - y))**2 != abs(x - y) for x, y in combinations(family, 2))
    roots = [r*r for r in range(isqrt(n + phase) + 1)]
    adjacency = {}
    bad_pairs = 0
    local_edges = 0
    for x in a:
        root_windows = {
            x + sign * square + delta
            for sign in (-1, 1)
            for square in roots
            for delta in range(-phase, phase + 1)
        }
        for y in b:
            direct = any(
                isqrt(abs(x - y + delta))**2 == abs(x - y + delta)
                for delta in range(-phase, phase + 1)
            )
            assert direct == (y in root_windows)
        adjacency[x] = {
            y for y in b
            if abs(x - y) >= separation
            and abs(x - y) % modulus in squares
            and y not in root_windows
        }
        bad_pairs += sum(abs(x - y) < separation or y in root_windows for y in b)
        local_edges += sum(abs(x - y) % modulus in squares for y in b)
    matching = maximum_matching_size(a, set(b), adjacency)
    assert matching <= min(len(a), len(b))
    return len(a)*len(b), bad_pairs, local_edges, matching


if __name__ == "__main__":
    a = legal_digits(2)
    b = tuple(615 - x for x in a)
    first = check_fixture(625, a, b, (3, 5), 0, 40)
    second = check_fixture(625, a, b, (3, 5), 3, 40)
    third = check_fixture(810, a[::2], b[::2], (3, 7), 3, 90)
    fourth = check_fixture(1700, tuple(x + 140 for x in a), tuple(x + 910 for x in b),
                           (5, 7), 4, 110)
    assert second[3] <= first[3] and min(first[3], second[3], third[3], fourth[3]) > 0
    print("Total pairs, bad pairs, local edges, root-free matching:")
    print(first, second, third, fourth)
