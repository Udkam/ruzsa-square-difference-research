"""Exhaustively check the finite bounds in power-contacts-and-windows.md.

Run from the project root with: python -B research/record_window_check.py
Point sets are bit masks for the half-open interval [0,n).
"""

from math import isqrt

from square_block_experiment import extremizers
from translation_matching_checks import first_safe_shift


def independent_sets(n):
    """Produce each subset with no positive square difference once."""
    squares = [k * k for k in range(1, isqrt(n - 1) + 1)]
    forbidden = [sum(1 << (x + d) for d in squares if x + d < n)
                 for x in range(n)]

    def visit(mask, candidates):
        yield mask
        while candidates:
            bit = candidates & -candidates
            candidates ^= bit
            x = bit.bit_length() - 1
            yield from visit(mask | bit, candidates & ~forbidden[x])

    yield from visit(0, (1 << n) - 1)


def squarefree_part(h):
    for k in range(isqrt(h), 0, -1):
        if h % (k * k) == 0:
            return h // (k * k)


def safe(mask, h, n):
    union = mask | (mask << h)
    return all(union & (union >> (k * k)) == 0
               for k in range(1, isqrt(n + h - 1) + 1))


def full_windows_73():
    # Enumerate full windows independently of the published cardinality table.
    templates = [sum(1 << x for x in points) for points in extremizers(73)]
    assert len(templates) == 12 and all(mask.bit_count() == 20 for mask in templates)

    checked = []
    for h in range(1, 126):
        squares = [j * j for j in range(1, isqrt(72 + h) + 1)]
        feasible = 0
        for left in templates:
            for right in templates:
                union = left | (right << h)
                if all(union & (union >> d) == 0 for d in squares):
                    feasible += 1
        checked.append(feasible)
    assert not any(checked[:-1]) and checked[-1] == 4
    print("At n=73 the 12 full templates first coexist at distance 125 (4 ordered pairs).")


def main():
    limit = 20
    sizes = [0] + [len(extremizers(n)[0]) for n in range(1, 2 * limit + 1)]
    cases = 0
    print(" n   D   #opt   first safe shift (min, max over optimizers)")
    for n in range(1, limit + 1):
        first_shifts = []
        for mask in independent_sets(n):
            size = mask.bit_count()
            for h in range(1, n + 1):
                if not safe(mask, h, n):
                    continue
                gain = (mask | (mask << h)).bit_count() - size
                assert 2 * size <= sizes[n + h] + sizes[n - h], (n, h, mask)
                assert size <= ((n + h - 1) // h) * gain, (n, h, mask)
                assert size <= (squarefree_part(h) - 1) * gain, (n, h, mask)
                cases += 1
            if size == sizes[n]:
                points = [x for x in range(n) if mask & (1 << x)]
                first_shifts.append(first_safe_shift(points, n))
        if n in (8, 12, 16, limit):
            print(f"{n:2d} {sizes[n]:3d} {len(first_shifts):6d}"
                  f"   {min(first_shifts)}, {max(first_shifts)}")
    print(f"Verified all three inequalities in {cases} admissible cases.")
    full_windows_73()


if __name__ == "__main__":
    main()
