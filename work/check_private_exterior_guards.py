"""Build and check private square neighbours for two exterior intervals."""
from fractions import Fraction
from itertools import combinations
from math import isqrt, prod


def has_square_gap(x, y):
    d = abs(x - y)
    return d != 0 and isqrt(d) ** 2 == d


def verify():
    length, width, copies = 25**3, 7, 2
    digits = [5 * j + i for j in range(5) for i in (0, 2)]
    original = {a + 25 * b + 625 * c for a in digits for b in digits for c in digits}
    exterior = tuple(range(-width, 0)) + tuple(range(length, length + width))
    guards = {}
    square_offsets = [s * s for s in range(1, isqrt(length + 2 * width) + 1)]
    removed = set()
    for z in exterior:
        direction = 1 if z < 0 else -1
        for _ in range(copies):
            choices = []
            for gap in square_offsets:
                y = z + direction * gap
                if not length // 3 <= y <= 2 * length // 3:
                    continue
                if any(w != z and has_square_gap(y, w) for w in exterior):
                    continue
                if y in guards or any(has_square_gap(y, g) for g in guards):
                    continue
                cost = {a for d in square_offsets for a in (y + d, y - d) if a in original}
                choices.append((len(cost - removed), y, cost))
            assert choices
            _, y, cost = min(choices, key=lambda item: item[:2])
            guards[y] = z
            removed.update(cost)
    result = (original - removed) | set(guards)
    assert all(a + d not in result for a in result for d in square_offsets)
    assert all([w for w in exterior if has_square_gap(y, w)] == [z] for y, z in guards.items())
    assert all(sum(w == z for w in guards.values()) == copies for z in exterior)
    # Reuse one of the two private neighbours at each requested point.
    core = {a for a in result if all(not has_square_gap(a, z) for z in exterior)}
    one_guard = {z: next(y for y, w in guards.items() if w == z) for z in exterior}
    independent = [frozenset()]
    for z in exterior:
        independent += [s | {z} for s in independent if all(not has_square_gap(z, t) for t in s)]
    best = sorted(max(independent, key=len))
    for target in range(len(best) + 1):
        free = set(best[:target])
        planted = core | {y for z, y in one_guard.items() if z not in free}
        neighbours = {z: {a for a in planted if has_square_gap(z, a)} for z in exterior}
        gain = max(len(s) - len(set().union(*(neighbours[z] for z in s))) for s in independent)
        assert gain == target
    print(f"L={length}, H={width}, k={copies}, initial={len(original)}, "
          f"removed={len(removed)}, guards={len(guards)}, final={len(result)}, "
          f"all gains 0..{len(best)} verified")


def verify_parallel_edges(depth=7):
    vs = [3 ** (2 * j + 1) for j in range(depth)]
    q = 1000 * 3 ** (2 * depth) + 1
    denominator = prod(q * q + v * v for v in vs)
    length = 2 * denominator**2 - 1
    points = [(Fraction(1), Fraction(1))]
    for v in vs:
        den = q * q + v * v
        u, t = Fraction(q * q - v * v, den), Fraction(2 * q * v, den)
        points += [(a * u - b * t, a * t + b * u) for a, b in points]
    old = []
    for a, b in points:
        u, t = denominator * a, denominator * b
        assert u.denominator == t.denominator == 1
        x = int(u) ** 2 - 1
        assert length - x == int(t) ** 2 and length <= 3 * x <= 2 * length
        old.append(x)
    assert len(set(old)) == 2**depth
    assert all(not has_square_gap(x, y) for x, y in combinations(old, 2))
    assert not has_square_gap(-1, length)
    print(f"d={depth}, L has {len(str(length))} digits, "
          f"independent common neighbours={len(old)}")


def verify_four_vertex_pattern():
    # The grid 1,16;49,64 consists of four squares. Its side differences
    # 48 and 15 allow the four exterior labels to be selected together.
    specs = [(u, v) for (u, v), k in [((1, 0), 1), ((1, 15), 2),
                                      ((49, 0), 3), ((49, 15), 1)] for _ in range(k)]
    count = len(specs)
    modulus = 7 ** (2 * count + 2)
    q = 1000 * 7 ** (2 * count) + 1
    vs = [7 ** (2 * j + 1) for j in range(count)]
    scale = 5 * prod(q * q + v * v for v in vs)
    base = modulus**5 * scale**2 + 1
    length = (scale * base)**2
    labels = [-scale**2 * modulus**2 * j for j in (1, 49)]
    labels += [length + scale**2 * modulus**2 * j for j in (0, 15)]
    assert all(not has_square_gap(x, y) for x, y in combinations(labels, 2))
    old = []
    for (u, v), step in zip(specs, vs):
        small = modulus * isqrt(u + v)
        a, b = Fraction(4 * base - 3 * small, 5), Fraction(3 * base + 4 * small, 5)
        den = q * q + step * step
        real = ((q * q - step * step) * a - 2 * q * step * b) / den
        imag = (2 * q * step * a + (q * q - step * step) * b) / den
        assert (real * scale).denominator == (imag * scale).denominator == 1
        left = -scale**2 * modulus**2 * u
        right = length + scale**2 * modulus**2 * v
        x = left + int(real * scale) ** 2
        assert right - x == int(imag * scale) ** 2 and length <= 3 * x <= 2 * length
        assert {z for z in labels if has_square_gap(x, z)} == {left, right}
        width = 49 * modulus**2 * scale**2 + 1
        assert width < min(2 * abs(int(real * scale)) - 1, 2 * abs(int(imag * scale)) - 1)
        old.append(x)
    assert len(set(old)) == len(old) and all(not has_square_gap(x, y) for x, y in combinations(old, 2))
    print(f"four exterior vertices, multiplicities 1,2,3,1, L has {len(str(length))} digits")


if __name__ == "__main__":
    verify()
    verify_parallel_edges()
    verify_four_vertex_pattern()
