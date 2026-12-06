"""Verify the single-layout counting and matching bounds by direct enumeration."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import isqrt, sqrt


def square(d):
    return d > 0 and isqrt(d) ** 2 == d


def extremizers(n):
    best, winners = 0, []
    for mask in range(1 << n):
        if mask.bit_count() < best:
            continue
        points = tuple(i for i in range(n) if mask & (1 << i))
        if any(square(y - x) for x, y in combinations(points, 2)):
            continue
        if len(points) > best:
            best, winners = len(points), []
        winners.append(points)
    return winners


def maximum_packing(triangles):
    def search(i, occupied):
        if i == len(triangles):
            return 0
        best = search(i + 1, occupied)
        if occupied.isdisjoint(triangles[i]):
            best = max(best, 1 + search(i + 1, occupied | triangles[i]))
        return best
    return search(0, frozenset())


def verify(a, b, c, roots):
    layout = defaultdict(list)
    for x, y, z, r in product(a, b, c, roots):
        h, g = 9 * r * r + x - y, 25 * r * r + x - z
        tri = frozenset((x, h + y, g + z))
        assert len(tri) == 3 and all(square(v - u)
                                     for u, v in combinations(sorted(tri), 2))
        layout[h, g].append(tri)
    total_edges = sum(map(len, layout.values()))
    assert total_edges == len(a) * len(b) * len(c) * len(roots)
    total_degrees, total_matching = 0, 0
    for edges in layout.values():
        assert len(edges) == len(set(edges))
        degree = Counter(v for e in edges for v in e)
        square_sum = sum(d * d for d in degree.values())
        matching = maximum_packing(edges)
        assert matching * square_sum >= len(edges) ** 2
        total_degrees += square_sum
        total_matching += matching
    assert total_matching * total_degrees >= total_edges**2
    differences = Counter(t * t - r * r for r, t in product(roots, repeat=2) if r != t)
    max_rep = max(differences.values(), default=0)
    m = len(a)
    assert total_degrees <= 3 * total_edges + 3 * m**4 * max_rep
    return len(layout), total_edges, Fraction(total_edges**2, total_degrees)


def verify_narrow_menus():
    n = 10**40
    examples = 0
    for thinning, start1, start2 in product((10, 1000), (n, 3 * n), (n, 2 * n)):
        length = n // thinning
        for a, b, c in ((n // 25, n // 2, 23 * n // 25),
                        (23 * n // 25, n // 25, 23 * n // 25)):
            s1, s2 = start1 + length // 2 + b - a, start2 + length // 2 + c - b
            ratio = sqrt(s2 / s1)
            q = 10000 * thinning
            k = round(q * ratio / (1 + sqrt(1 + ratio * ratio)))
            u, v, w = q * q - k * k, 2 * q * k, q * q + k * k
            assert u * u + v * v == w * w
            assert abs(v * v * s1 - u * u * s2) * 100 <= length * u * u
            # Integer endpoints of a whole common root interval.
            rmin = max(isqrt((s - length // 20 - 1) // (coef * coef)) + 1
                       for s, coef in ((s1, u), (s2, v)))
            rmax = min(isqrt((s + length // 20) // (coef * coef))
                       for s, coef in ((s1, u), (s2, v)))
            assert rmax >= rmin
            for r in (rmin, rmax):
                for i, j, l in product((0, length // 100), repeat=3):
                    assert start1 <= (u * r)**2 + a + i - b - j <= start1 + length
                    assert start2 <= (v * r)**2 + b + j - c - l <= start2 + length
            examples += 1
    return examples


if __name__ == "__main__":
    runs = 0
    for n in (6, 7, 8, 10, 12):
        opt = extremizers(n)
        a, b, c = opt[0], opt[len(opt) // 2], opt[-1]
        for roots in ((2, 3, 4, 5), (4, 5, 7, 8)):
            layouts, edges, certified = verify(a, b, c, roots)
            print(f"n={n}, M={len(a)}, layouts={layouts}, triangles={edges}, "
                  f"summed matching bound={certified}")
            runs += 1
    # Force two true triangles in the same layout to share their first vertex.
    a, b, c, roots = (0, 2), (0, 207), (0, 575), (11, 12)
    assert all(not square(v - u) for shore in (a, b, c)
               for u, v in combinations(shore, 2))
    verify(a, b, c, roots)
    degrees = Counter((9 * r * r - y, 25 * r * r - z)
                      for y, z, r in product(b, c, roots))
    direct = sum(deg * (deg - 1) for deg in degrees.values())
    predicted = 0
    for r, s in product(roots, repeat=2):
        if r != s:
            t = s * s - r * r
            predicted += sum(y + 9 * t in b for y in b) * sum(z + 25 * t in c for z in c)
    assert direct == predicted == 2
    examples = verify_narrow_menus()
    print(f"All {runs} prescribed-extremizer counts, overlap identities "
          f"and {examples} narrow-menu geometries passed.")
