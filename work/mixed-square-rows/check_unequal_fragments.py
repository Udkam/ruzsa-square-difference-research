"""Check signed window counts, exact real-scale boxes, and a sparse-marker escape."""

from fractions import Fraction
from itertools import product
from math import ceil, floor, gcd, isqrt


def square(d):
    return d >= 0 and isqrt(d) ** 2 == d


def end_edges(m, n, sign_i, sign_j, x0, y0, high, width, same_layer, by_roots):
    def edge(u, v):
        x = x0 + sign_i * u
        y = y0 - sign_j * v
        if same_layer and square(abs(y - x)):
            return None
        return tuple(sorted((x, y))) if same_layer else (x, y)

    hits = set()
    if by_roots:
        g = gcd(m, n)
        step = m // g
        for r in range(1, isqrt(high) + 1):
            rest = high - r * r
            if rest % g:
                continue
            first_v = (rest // g) * pow(n // g, -1, step) % step
            for v in range(first_v, width + 1, step):
                u = (rest - n * v) // m
                if 0 <= u <= width:
                    hits.add(edge(u, v))
    else:
        for u, v in product(range(width + 1), repeat=2):
            gap = high - m * u - n * v
            if gap > 0 and square(gap):
                hits.add(edge(u, v))
    hits.discard(None)
    return hits


def check_signed_windows():
    configs = overlapped = edges = equal_maps = 0
    for m, n in product((1, 4, 9, 16), repeat=2):
        for si, sj in product((-1, 1), repeat=2):
            for x0, y0 in ((25, 140), (50, 51), (70, 70), (153, 22)):
                for same in (False, True):
                    width = 12
                    xwin = {x0 + si * k for k in range(width + 1)}
                    ywin = {y0 - sj * k for k in range(width + 1)}
                    highs = [29**2 + 3 * m + 6 * n, 39**2 + 4 * m + 5 * n]
                    if si * m == sj * n and si * m * (y0 - x0) > 0:
                        highs.append(si * m * (y0 - x0))
                    for high in highs:
                        identical = si * m == sj * n and high == si * m * (y0 - x0)
                        if same and identical:
                            continue
                        args = (m, n, si, sj, x0, y0, high, width, same)
                        direct = end_edges(*args, by_roots=False)
                        assert direct == end_edges(*args, by_roots=True)
                        assert not same or all(not square(abs(a - b)) for a, b in direct)
                        configs += 1
                        edges += len(direct)
                        overlapped += bool(xwin & ywin)
                        equal_maps += identical
    assert edges and overlapped and equal_maps
    return configs, edges, overlapped, equal_maps


def check_variable_boxes():
    # Modulo nine, -2 is a square and +2 is not. The first row precedes the second.
    boxes = [(9, 0, 0, 27), (36, 2, 27, 99)]
    scales = sorted({Fraction(n, d) for d in range(1, 10) for n in range(0, 5*d)})
    pairs = 0
    for z in scales:
        output = []
        for step, residue, left, right in boxes:
            count = floor(z * (right - left) / step)
            start = residue + step * (floor((z * left - residue) / step) + 1)
            raw = [start + step * i for i in range(count)]
            assert all(z * left < a <= z * right for a in raw)
            assert all(0 <= a - 1 < floor(99*z) for a in raw)
            output.append(raw)
        assert [len(row) for row in output] == [floor(3*z), floor(2*z)]
        for a, b in product(*output):
            assert a < b and not square(b - a)
            pairs += 1
    return len(scales), pairs


def check_sparse_shifts():
    markers = (2, 7, 13)
    assert all(not square(b - a) for a in markers for b in markers if a < b)
    X = 10000
    shifts = range(ceil(X/2), floor(3*X/4) + 1)
    good = [
        d for d in shifts
        if all(not square(abs(d + b - a)) and d + b != a for a, b in product(markers, repeat=2))
    ]
    assert len(good) >= len(shifts) - len(markers)**2 * (isqrt(X) + 1)
    return len(good), len(shifts)


if __name__ == "__main__":
    print("Signed windows (cases, edges, overlapping windows, identical maps across layers):",
          check_signed_windows())
    print("Real box scales and cross differences:", check_variable_boxes())
    print("Admissible sparse shifts out of the tested shifts:", check_sparse_shifts())
