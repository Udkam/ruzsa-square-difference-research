"""Finite checks for the exact interval partition and the single-cut padding identities."""

from itertools import combinations
from math import gcd, isqrt


def is_square(value: int) -> bool:
    return value >= 0 and isqrt(value) ** 2 == value


def avoids_squares(values) -> bool:
    return all(not is_square(abs(x - y)) for x, y in combinations(values, 2))


def check_partition(length: int, prime: int) -> tuple[int, int]:
    assert all(prime % d for d in range(2, isqrt(prime) + 1))
    assert 8 * length <= prime <= 16 * length
    root = (prime - 1) // 2
    radix, step = root**2, (root + 1) ** 2
    high_width = isqrt(length) ** 2
    width = radix * high_width
    pieces = []
    for residue in range(step):
        row = list(range(residue, width, step))
        cuts = [i for i in range(1, len(row)) if row[i] % radix < row[i - 1] % radix]
        assert len(cuts) <= 1
        ends = [0, *cuts, len(row)]
        for start, end in zip(ends, ends[1:]):
            piece = row[start:end]
            if piece:
                digits = [x % radix for x in piece]
                assert len(piece) <= length and avoids_squares(digits)
                assert len(set(digits)) == len(digits)
                assert all(x // radix < high_width for x in piece)
                assert all(b - a == step for a, b in zip(piece, piece[1:]))
                pieces.append(piece)
    assert len(pieces) <= 2 * step
    assert sorted(x for piece in pieces for x in piece) == list(range(width))
    # Include a final short block. The high trees are the two four-adic digit colors.
    upper = 4 * width - width // 3
    cells = (
        [x + width * v for x in piece for v in high if x + width * v < upper]
        for piece in pieces
        for high in ((0, 2), (1, 3))
    )
    assert sorted(x for cell in cells for x in cell) == list(range(upper))
    return len(pieces), upper


def check_padding(t: int, prime: int, length: int, q: int) -> int:
    assert gcd(6 * t * q, prime) == 1 and length <= prime
    radix = t**2
    lower = isqrt(12 * radix) + 1
    stride = q * prime
    g = lower + (3 * t - lower) % stride
    if (g - 3 * t) % prime**2 == 0:
        g += stride
    rise, step = g**2 - 12 * radix, g**2 - 9 * radix
    assert 0 < rise and step == 3 * radix + rise
    assert step % q == 0 and step % prime == 0 and step % prime**2

    def pad(x):
        return x % radix + 4 * radix * (x // radix)

    seed = (0, 2, 5, 7, 10, 12, 15)
    assert avoids_squares(seed)
    count = 0
    for shift in (0, radix // 3, radix - 1):
        starts = [prime**2 * z + shift for z in seed]
        starts = [y for y in starts if y % radix + (length - 1) * rise + q - 1 < radix]
        rows = [[y + step * j for j in range(length)] for y in starts]
        points = [x for row in rows for x in row]
        assert len(set(points)) == len(points) and avoids_squares(points)
        for u in range(q):
            for y, row in zip(starts, rows):
                assert all(pad(x + u) == pad(y + u) + g**2 * j for j, x in enumerate(row))
                assert len({x % q for x in row}) == 1
                count += len(row)
    assert count > 0
    return count


if __name__ == "__main__":
    partitions = [check_partition(n, p) for n, p in ((4, 37), (8, 67), (9, 73), (12, 97))]
    pads = [check_padding(*args) for args in ((512, 13, 5, 1), (8192, 13, 5, 3), (30000, 17, 8, 5))]
    print(f"Partition pieces {sum(n for n, _ in partitions)}; integers {sum(w for _, w in partitions)}")
    print(f"Padding equalities {sum(pads)}; all input pairs checked for square differences")
