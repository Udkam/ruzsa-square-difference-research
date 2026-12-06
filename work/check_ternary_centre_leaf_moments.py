"""Check ternary cross-leaf compatibility and the summed factorial moment."""
from collections import Counter
from math import isqrt
from random import Random


def make_leaves(depth, left, right):
    nodes = [(0, left, right)]
    for h in range(depth):
        children = []
        for a, lo, hi in nodes:
            mid = (lo + hi) // 2
            for digit, lower, upper in ((0, lo, mid), (2, mid, hi)):
                for high in range(3):
                    children.append((a + 9**h * (digit + 3 * high), lower, upper))
        nodes = children
    return nodes


def verify(depth, width):
    left = 1000
    right = left + width
    q = 9**depth
    loc = {}
    for leaf, (a, lo, hi) in enumerate(make_leaves(depth, left, right)):
        origin = lo + (a - lo) % q
        for x in range(origin, hi, q):
            assert x not in loc
            loc[x] = (leaf, (x - origin) // q)
    for x, (leaf, _) in loc.items():
        for r in range(1, isqrt(right - x) + 1):
            if x + r * r in loc:
                assert loc[x + r * r][0] == leaf
    seed = (0, 2, 5)
    diffs = Counter(q * (u - v) for u in seed for v in seed if u != v)
    upper = sum(count * sum(abs(d) % k == 0 for k in range(1, abs(d) + 1))
                for d, count in diffs.items())
    peak = 0
    for y in range(right + 10, right + 1210):
        hits = Counter()
        for r in range(isqrt(y - right + 1), isqrt(y - left) + 1):
            x = y - r * r
            if x not in loc:
                continue
            leaf, position = loc[x]
            for t in seed:
                hits[leaf, position - t] += 1
        factorial = sum(n * (n - 1) for n in hits.values())
        assert factorial <= upper
        peak = max(peak, factorial)
    print(f"d={depth}, leaves={6**depth}, candidate positions={len(loc)}, "
          f"tested exterior points=1200, peak ordered pairs={peak}, common divisor bound={upper}")


def verify_wide_anchor_rows():
    rng = Random(14)
    q, low, high, start, h = 13, 140000, 240000, 350000, 120
    sq = {i * i % q for i in range(1, q)}
    residues = []
    for r in range(q):
        if all((r - s) % q not in sq for s in residues):
            residues.append(r)
    digits = [5 * j + t for j in range(5) for t in (0, 2)]
    seed = [25 * a + b for a in digits for b in digits]
    centers = set()
    exceptions = 0
    def adjacent(a, b):
        delta = abs(a - b)
        return delta > 0 and isqrt(delta) ** 2 == delta
    for row in range(q * q):
        if row % q not in residues:
            continue
        first = low + (row - low) % (q * q)
        anchors = set()
        special = start + (row - start) % (q * q)
        if special < start + h:
            exceptions += 1
            candidates = [special - q * q * v * v for v in range(1, isqrt(special // (q*q)) + 1)
                          if low <= special - q * q * v * v < high]
            rng.shuffle(candidates)
            for x in candidates:
                if all(not adjacent(x, a) for a in anchors):
                    anchors.add(x)
                if len(anchors) >= 2:
                    break
            assert len(anchors) >= 2
        shift = rng.randrange(-300, 25)
        regular = {first + (z + shift) * q * q for z in seed}
        centers.update(x for x in regular if low <= x < high
                       and all(not adjacent(x, a) for a in anchors))
        centers.update(anchors)
    assert all(x + s * s not in centers for x in centers for s in range(1, isqrt(high - x) + 1))
    degrees = [sum(y - s * s in centers for s in range(1, isqrt(y - low) + 1))
               for y in range(start, start + h)]
    assert min(degrees) >= 1
    print(f"wide rows q={q}, centres={len(centers)}, exterior={h}, "
          f"protected exceptional rows={exceptions}, minimum exterior degree={min(degrees)}")


if __name__ == "__main__":
    for depth, width in ((1, 1600), (2, 8000), (3, 26000)):
        verify(depth, width)
    verify_wide_anchor_rows()
