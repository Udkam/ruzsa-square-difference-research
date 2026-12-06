"""Check the low-label matching, physical shifts and a finite covering example."""

from itertools import combinations
from math import isqrt, log
from random import Random

from check_equal_residue_translate_families import is_square_distance


LOW = [a+5*j for a in (0, 2) for j in range(5)]


def labels(k):
    if k == 0:
        return [0]
    return [a+25*b for a in LOW for b in labels(k-1)]


def matching(h, k):
    if k == 0:
        return [(0, 0)]
    u = h % 5
    if u in (1, 4):
        return [(a, a) for a in labels(k)]
    if u in (2, 3):
        inc = 2 if u == 2 else -2
        return [(a, a+inc) for a in labels(k) if (a % 5) == (0 if u == 2 else 2)]
    pairs = []
    for a in LOW:
        b = (a-h) % 25
        hnext = (h+b-a)//25
        pairs.extend((a+25*x, b+25*y) for x, y in matching(hnext, k-1))
    return pairs


def check_low_levels():
    count = 0
    for k, shifts in [(1, range(25)), (2, range(625)), (3, range(-400, 401, 13))]:
        Q = 25**k
        allowed = set(labels(k))
        squares = {i*i % Q for i in range(Q)}
        for h in shifts:
            pairs = matching(h, k)
            assert len(pairs) >= len(allowed)//2
            assert len(set(x for x, _ in pairs)) == len(pairs)
            assert len(set(y for _, y in pairs)) == len(pairs)
            for a, b in pairs:
                assert a in allowed and b in allowed
                assert (h+b-a) % Q in squares and -(h+b-a) % Q in squares
            count += 1
    return count


def check_root_offsets():
    Q, p = 25, 4001
    assert all(p % d for d in range(2, isqrt(p)+1))
    U = p*p
    w = Q*U
    m = p//2000
    tested = 0
    for h in (-3*w+2, -w, -2, 0, 3, w+5, 3*w):
        for a, b in matching(h, 1):
            H = h+b-a
            sign = 1 if H >= 0 else -1
            root0 = next(x for x in range(Q) if (x*x-sign*H) % Q == 0)
            lower = isqrt(abs(H) + (w+63)//64 - 1)+1
            upper = isqrt(abs(H) + w//32)
            r = lower+(root0-lower) % Q
            offsets = {}
            while r <= upper:
                n = (sign*r*r-H)//Q
                for e in range(-m//2, m//2+1):
                    v = n-p*e
                    assert abs(v) < U//8
                    offsets[v] = offsets.get(v, 0)+1
                    assert H+Q*(v+p*e) == sign*r*r
                r += Q
            assert offsets and max(offsets.values()) <= 2
            tested += 1
    return tested


def finite_cover():
    w = 129
    rng = Random(145)
    for _ in range(500):
        pair = []
        for _side in range(2):
            positions = list(range(w))
            rng.shuffle(positions)
            sub = []
            for x in positions:
                if all(not is_square_distance(x, y) for y in sub):
                    sub.append(x)
            pair.append(sub)
        A, B = pair
        phases = set()
        for r in range(1, isqrt(4*w)+1):
            for x in A:
                for y in B:
                    phases.update((x-y+r*r, x-y-r*r))
        if all(h in phases for h in range(-3*w, 3*w+1)):
            assert all(not is_square_distance(x, y) for sub in pair for x, y in combinations(sub, 2))
            return w, len(A), len(B), 6*w+1
    raise AssertionError("No all-shift cover found in this finite sample")


def check_single_template():
    checked = 0
    for prime in (11, 13, 17, 19, 23, 29, 31):
        units = set(range(1, prime))
        squares = {i*i % prime for i in units}
        nonresidues = units-squares
        for h in units:
            good = [u for u in nonresidues if (h+25*u) % prime in squares]
            assert 4*len(good) >= prime-5
            checked += 1
    w = 129
    rng = Random(1647)
    for _ in range(1000):
        positions = list(range(w))
        rng.shuffle(positions)
        thin = []
        for x in positions:
            if all(not is_square_distance(x, y) for y in thin):
                thin.append(x)
        differences = {x-y for x in thin for y in thin if x != y}
        powers = [r*r for r in range(1, isqrt(4*w)+1)]
        covered = {gap+s for gap in differences for s in powers}
        covered.update(gap-s for gap in differences for s in powers)
        if all(h in covered for h in range(1, 3*w+1)):
            assert not any(is_square_distance(x, y) for x, y in combinations(thin, 2))
            return checked, len(thin), 6*w
    raise AssertionError("No nontrivial single-template cover found in this sample")


def check_cleaning_graphs():
    w = 129
    count_divisors = [sum(n % d == 0 for d in range(1, n+1)) for n in range(3*w+1)]
    rng = Random(199)
    chosen = {x for x in range(w) if rng.randrange(12) == 0}
    original = {frozenset((x, y)) for x, y in combinations(chosen, 2) if is_square_distance(x, y)}
    forbidden = set().union(*original) if original else set()
    checked = 0
    for shift in range(3*w+1):
        neighbours = {
            x: {y for y in range(w//2, 3*w//4) if is_square_distance(x, y+shift)}
            for x in range(w//4)
        }
        for x, z in combinations(neighbours, 2):
            assert len(neighbours[x] & neighbours[z]) <= count_divisors[z-x]
        if shift:
            common = sum(is_square_distance(x, y) for x, row in neighbours.items() for y in row)
            assert common <= w*count_divisors[shift]
        edges = {frozenset((x, y)) for x, row in neighbours.items() for y in row if x in chosen and y in chosen}
        removed = {e for e in edges if e & forbidden}
        contaminated = {e for e in edges if any(e & old for old in original)}
        assert removed == contaminated
        checked += 1
    return checked


if __name__ == "__main__":
    alpha = log(10)/log(25)
    print(f"Low matching instances: {check_low_levels()}")
    print(f"Physical root and central offset classes: {check_root_offsets()}")
    print(f"Actual cover (width, first size, second size, consecutive shifts): {finite_cover()}")
    print(f"Guard character checks, single-template size, nonzero shifts: {check_single_template()}")
    print(f"Quarter-window codegrees and internal-edge cleaning graphs: {check_cleaning_graphs()}")
    print(f"Logarithmic exponent: {(alpha-.25)/(alpha-.5):.12f}")
