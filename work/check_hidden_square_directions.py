"""Check physical distance graphs and their line decompositions with integers."""

from collections import Counter, defaultdict
from functools import cache
from itertools import combinations, product
from math import isqrt


def positive_square(distance):
    return distance > 0 and isqrt(distance)**2 == distance


def independent_number(points):
    """Exact deletion/contraction recurrence on a finite induced square graph."""
    n = len(points)
    adjacency = [0]*n
    for i, j in combinations(range(n), 2):
        if positive_square(abs(points[i] - points[j])):
            adjacency[i] |= 1 << j
            adjacency[j] |= 1 << i

    @cache
    def solve(mask):
        if not mask:
            return 0
        choices = [i for i in range(n) if (mask >> i) & 1]
        vertex = max(choices, key=lambda i: (mask & adjacency[i]).bit_count())
        if not mask & adjacency[vertex]:
            return len(choices)
        remaining = mask ^ (1 << vertex)
        return max(solve(remaining), 1 + solve(remaining & ~adjacency[vertex]))

    return solve((1 << n) - 1)


def three_prime_example():
    periods = (509, 743, 773)
    k = 3
    seed = [0, 2]
    assert all(all(p % i for i in range(2, isqrt(p) + 1)) for p in periods)
    assert sum(periods) == 45**2
    directions = 0
    for c in product(range(-k+1, k), repeat=3):
        if len(set(c)) == 1:
            continue
        for shift in (0, 2, -2):
            delta = abs(sum(a*p for a, p in zip(c, periods)) + shift)
            assert isqrt(delta)**2 != delta
            directions += 1
    points = {(*t, b): sum(x*p for x, p in zip(t, periods)) + b
              for t in product(range(k), repeat=3) for b in seed}
    assert len(set(points.values())) == 54
    edges = []
    for (a, x), (b, y) in combinations(points.items(), 2):
        if positive_square(abs(x-y)):
            delta = [v-w for v, w in zip(a[:3], b[:3])]
            assert a[-1] == b[-1] and len(set(delta)) == 1 and abs(delta[0]) == 1
            edges.append((a, b))
    assert len(edges) == 16
    for coord, layer in product(range(3), range(k)):
        face = [x for t, x in points.items() if t[coord] == layer]
        assert len(face) == independent_number(face) == 18
    assert independent_number(list(points.values())) == 40
    repaired = {
        key: x + int(all(v < 2 for v in key[:3]) and any(key[:3]))
        for key, x in points.items()
    }
    assert sum(repaired[key] != x for key, x in points.items()) == 14
    assert len(set(repaired.values())) == 54
    assert all(not positive_square(abs(x-y)) for x, y in combinations(repaired.values(), 2))
    return directions, len(edges)


def two_group_example():
    # v_0=(1,-1,0,0), v_1=(0,0,1,-1). A multiple of 7 or 11
    # of valuation one separates every pair of distinct product fibers.
    k = 3
    guards = [7, 11]
    modulus = (7*11)**2
    s = 10*7*11
    n = 100*k*s*s
    seed = [modulus*b for b in (0, 2, 5)]
    periods = []
    for j, p in enumerate(guards):
        other = guards[1-j]
        residue = next(t for t in range(0, modulus, other**2) if t % p**2 == p)
        high = 3*n//2 + residue
        periods.extend([high, high - s*s*k**j])
    assert all(n <= p < 2*n for p in periods)
    assert len(set(periods)) == 4
    fibers = defaultdict(list)
    for t in product(range(k), repeat=4):
        identity = (t[0]+t[1], t[2]+t[3])
        base = sum(x*p for x, p in zip(t, periods))
        fibers[identity].extend(base+b for b in seed)
    all_points = [x for values in fibers.values() for x in values]
    assert len(set(all_points)) == len(seed)*k**4
    for a, b in combinations(fibers, 2):
        assert not any(positive_square(abs(x-y)) for x in fibers[a] for y in fibers[b])
    j_capacity = independent_number([x + s*s*j for x in seed for j in range(k*k)])
    alpha = sum(independent_number(points) for points in fibers.values())
    assert k**2*j_capacity <= 2*alpha <= 2*len(fibers)*j_capacity
    sizes = Counter(len(points)//len(seed) for points in fibers.values())
    return len(fibers), sorted(sizes.items()), j_capacity, alpha


def check_phase_images():
    for n in range(5, 29):
        if n <= 25:
            phases = [z % 5 for z in range(n)]
            expected = 5
        else:
            colors = "2012010120121201012010120120"
            phases = [(0, 9, 25)[int(c)] for c in colors[:n]]
            expected = 3
        assert len(set(phases)) == expected and max(phases) < n
        for i, j in combinations(range(n), 2):
            if positive_square(j-i):
                assert positive_square(abs(phases[j]-phases[i]))


def thick_prime_box_example():
    periods = (136139149, 141780193, 172072027)
    assert sum(periods) == 21213**2
    assert all(all(p % i for i in range(2, isqrt(p)+1)) for p in periods)

    def distance_to_square(value):
        root = isqrt(value)
        return min(value-root**2, (root+1)**2-value)

    cross_gaps = [
        distance_to_square(abs(sum(v*p for v, p in zip(c, periods))))
        for c in product(range(-4, 5), repeat=3) if len(set(c)) > 1
    ]
    assert min(cross_gaps) == 146
    assert min(distance_to_square(k*sum(periods)) for k in (2, 3)) >= 146
    assert 2*21213-1 > 146
    lengths = Counter()
    for start in product(range(5), repeat=3):
        if min(start) == 0:
            lengths[5-max(start)] += 1

    @cache
    def row_capacity(mask):
        return independent_number([z for z in range(5) if mask & (1 << z)])

    def best_on_line(seed, palette, length):
        best = 0
        for phases in product(palette, repeat=length):
            layers = defaultdict(int)
            for z, phase in enumerate(phases):
                for b in seed:
                    layers[b+phase] |= 1 << z
            best = max(best, sum(row_capacity(mask) for mask in layers.values()))
        return best

    def profile(seed):
        return [
            max(sum(count*best_on_line(seed, palette, length)
                    for length, count in lengths.items())
                for palette in combinations(range(5), choices))
            for choices in range(1, 6)
        ]

    single = profile((0,))
    full = profile((0, 2, 5))
    assert single == [80, 124, 125, 125, 125]
    assert full == [240, 372, 374, 374, 375]
    return single, full


if __name__ == "__main__":
    tests, edges = three_prime_example()
    print(f"three primes: {tests} signed tests, 54 points, 9 legal 18-point faces, "
          f"{edges} square edges, exact optimum 40; 14 unit shifts repair all 54")
    check_phase_images()
    print("square-preserving maps verified for U=5..25 (5 values) and U=26..28 (3 values)")
    print("thick prime box: exact capacity with one to five shifts, for each seed:",
          thick_prime_box_example())
    print("two integer pairs (fiber count, volume histogram, block optimum, total optimum):",
          two_group_example())
