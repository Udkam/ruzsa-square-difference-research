"""Check a finite capacity that separates two and three rank cuts."""

from math import isqrt

from check_equal_residue_translate_families import is_square_distance, largest_independent_set


def positive_square(n):
    return n > 0 and isqrt(n) ** 2 == n


def main():
    limit = 27
    solve = largest_independent_set(limit)
    actual = [solve((1 << n) - 1).bit_count() for n in range(limit + 1)]
    assert actual[limit - 1] == actual[limit] == 10
    candidate = [*actual[:-1], 11]
    jumps = [n for n in range(1, limit + 1) if candidate[n] > candidate[n - 1]]
    assert all(candidate[n] - candidate[n - 1] in (0, 1) for n in range(1, limit + 1))
    assert all(candidate[n] <= candidate[x] + candidate[n - x]
               for n in range(limit + 1) for x in range(n + 1))
    assert all(candidate[n] == candidate[n - 1]
               for n in range(2, limit + 1) if positive_square(n - 1))
    for n in jumps:
        for m in jumps:
            d = m - n
            if positive_square(d):
                penalty = 1 + int(positive_square(n) and d in jumps)
                assert candidate[m] - candidate[n] <= candidate[d] - penalty
        if 2 <= n < limit:
            assert candidate[limit] < candidate[n] + candidate[limit - n]

    diameters = [0, *(n - 1 for n in jumps)]
    checked_two = 0
    for rank in range(3, len(diameters)):
        for first_step in range(1, rank - 1):
            a = diameters[1 + first_step]
            b = diameters[rank - first_step]
            slack = diameters[rank] - a - b
            assert any(not positive_square(a + e) and not positive_square(b + slack - e)
                       for e in range(slack + 1))
            checked_two += 1

    a, b, c = (diameters[1 + step] for step in (4, 2, 4))
    assert (a, b, c) == (10, 5, 10)
    assert positive_square(a + b + c)
    assert diameters[11] == a + b + c + 1
    for ea, eb, ec in ((1, 0, 0), (0, 1, 0), (0, 0, 1)):
        assert is_square_distance(a + ea + b + eb, 0) or is_square_distance(b + eb + c + ec, 0)
    print(f"{checked_two} two-cut constraints pass, all three one-unit repairs fail")


if __name__ == "__main__":
    main()
