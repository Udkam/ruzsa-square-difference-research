"""Check actual square four-cycles, integral curvature, and disjoint planted banks."""

from itertools import combinations
from math import isqrt


def positive_square(value):
    return value > 0 and isqrt(value) ** 2 == value


def enumerate_rectangles(width):
    checked = 0
    biggest_shift = 0
    for shift in range(width, width * isqrt(width) + width):
        # Each left row stores the actual local coordinates of its right neighbours.
        rows = [
            {y for y in range(width) if positive_square(shift + y - x)}
            for x in range(width)
        ]
        largest_common = 0
        for low, high in combinations(range(width), 2):
            u = high - low
            common = sorted(rows[low] & rows[high])
            largest_common = max(largest_common, len(common))
            if len(common) > 1:
                assert (8 * (len(common)-1)) ** 2 * (shift-width+1) ** 3 < (u*(width-1)) ** 2
            for first, last in combinations(common, 2):
                v = last - first
                start = shift + first - high
                delta = (isqrt(start+u) + isqrt(start+v)
                         - isqrt(start) - isqrt(start+u+v))
                assert delta >= 2 and delta % 2 == 0
                assert (u*v) ** 2 > 64 * start**3
                checked += 1
                biggest_shift = shift
        if 64 * (shift-width+1)**3 >= (width-1)**4:
            assert largest_common <= 1
    print(f"width={width}: {checked} actual four-cycles, last shift {biggest_shift}")


def exact_seed(width):
    neighbours = [sum(1 << j for j in range(i) if positive_square(i-j))
                  for i in range(width)]
    legal = [0]
    for i, mask in enumerate(neighbours):
        legal.extend([entry | (1 << i) for entry in legal if not entry & mask])
    best = max(legal, key=int.bit_count)
    return [i for i in range(width) if best >> i & 1]


def audit_plant(d):
    t = d + d*d
    r = 2*t*t - 2*t - 1
    k = 2*t
    shift = (r+k)**2
    u = shift - r*r
    v = (r+2*k)**2 - shift
    assert r*r+v == (r+k+2)**2
    assert u//d % d == v//d % d == (-4) % d
    assert v-u == 8*t*t
    j_labels = [(8*i) % d for i in range(d//2)]
    assert not any((a-b) % d in {4 % d, (-4) % d} for a, b in combinations(j_labels, 2))
    seed = exact_seed(15)
    starts = [d*j + d*d*e for j in j_labels for e in seed]
    left = [s+i for s in starts for i in (0, u)]
    right = [s+i for s in starts for i in (0, v)]
    for bank in (left, right):
        assert len(set(bank)) == 2*len(starts)
        assert all(not positive_square(abs(a-b)) for a, b in combinations(bank, 2))
    for s in starts:
        assert all(positive_square(shift+y-x) for x in (s, s+u) for y in (s, s+v))
    # In each local coordinate system all planted points are in the translate class z.
    signed_squares = {(sign*i*i) % d for i in range(d) for sign in (-1, 1)}
    seed2 = [width-i for width in (u, v) for i in seed]
    deletions = [sum((value-z) % d in signed_squares for value in seed2) for z in range(d)]
    assert sum(deletions) == len(seed2)*len(signed_squares)
    print(f"d={d}, t={t}, seed D(15)={len(seed)}, planted {len(starts)} disjoint real four-cycles")


if __name__ == "__main__":
    for n in (8, 15, 32, 48):
        enumerate_rectangles(n)
    for modulus in (3, 15, 105):
        audit_plant(modulus)
