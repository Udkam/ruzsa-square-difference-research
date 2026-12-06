"""Exhaust the square-step windows of small integer examples without an LP solver dependency."""
from fractions import Fraction
from math import gcd, isqrt
from check_peak_valley_covers import D, ceildiv, fractional_cover


def free(points):
    return all(isqrt(a - b)**2 != a - b for a in points for b in points if a > b)


def windows(x, points):
    # Each positive-step finite window is visited once for its root, start, and length.
    for q in range(1, isqrt(x - 1) + 1):
        for a in range(x):
            hits = 0
            for w, v in enumerate(range(a, x, q*q), 1):
                hits += v in points
                yield q, a, w, hits


def check_open():
    count = 0
    branches = set()
    for p, r, base in [(2, 3, (0, 2)), (3, 5, (0, 2, 5)), (5, 7, (0, 2))]:
        row = {p*p*b + p*r*j for b in base for j in range(p)}
        x = max(row) + 1
        assert len(row) == p * len(base) and free(row)
        for q, a, w, hits in windows(x, row):
            assert hits*p*p*r <= len(row)*(w - 1 + p*r)
            if q % p == 0 or q % r == 0:
                assert hits <= len(base)
            if w >= 2:
                branches.add((q % p == 0, q % r == 0))
            count += 1
        if (p, r) == (3, 5):
            pts = sorted(row)
            for u, h in [(3, 17), (7, 14), (13, 9)]:
                cons = {}
                for q, a, w, hits in windows(x, row):
                    if w <= h and hits:
                        mask = sum(1 << i for i, v in enumerate(pts)
                                   if 0 <= v-a <= (w-1)*q*q and (v-a) % (q*q) == 0)
                        price = D(ceildiv(u*w, x))
                        cons[mask] = min(price, cons.get(mask, price))
                opt, _, _ = fractional_cover(pts, cons)
                benchmark = min(Fraction(x * D(ceildiv(u*w, x)), w) for w in range(1, h+1))
                lower = benchmark / (Fraction(x, p*p*r) + benchmark / p)
                assert lower <= opt <= (1 + Fraction(h, x))*benchmark
                print(f'Open support X={x}, U={u}, H={h}: cost={opt}, ambient benchmark={benchmark}')
    assert {(False, False), (True, False), (False, True)} <= branches
    return count


def check_periodic():
    count = 0
    for p, r, base in [(2, 11, (0, 8)), (3, 11, (0, 8)), (5, 7, (0,)), (7, 3, (0,))]:
        # The even p=2 also satisfies the direct finite arithmetic check.
        period = p*p*r
        for x in {ceildiv(period, 2), period-1, period}:
            residues = {p*p*b % (p*r) for b in base}
            points = {v for v in range(x) if v % (p*r) in residues}
            assert free(base) and free(points)
            assert abs(len(points)*p*r - x*len(base)) <= p*r*len(base)
            for q, a, w, hits in windows(x, points):
                error = abs(hits*p*r - w*len(base))
                assert error <= 3*(p*r*len(base)+p*p)
                if gcd(q, p*r) == 1:
                    assert error < p*r*len(base)
                elif q % p == 0:
                    assert hits <= len(base)
                else:
                    assert hits <= ceildiv(p, r)
                count += 1
    return count


def gluing_sample():
    old = set()
    sizes = []
    for k in range(9, 16):
        y = 2**k
        p = next(j for j in range(isqrt(y)+1, 3*isqrt(y))
                 if all(j % v for v in range(2, isqrt(j)+1)))
        length = max(2, isqrt(y)//10)
        for shift in range(y, 3*y//2 + 1):
            group = {shift + p*j for j in range(length)}
            keep = {v for v in group if all(isqrt(v-b)**2 != v-b for b in old)}
            if 2*len(keep) >= length:
                break
        else:
            raise AssertionError('no good translation')
        assert min(keep) >= y and max(keep) < 2*y
        old.update(keep)
        assert free(old)
        sizes.append((length, len(keep)))
    return sizes


if __name__ == '__main__':
    print('Open windows:', check_open())
    print('Periodic windows:', check_periodic())
    print('Successive dyadic sample (candidate, kept):', gluing_sample())
