"""Integer checks for paper/drafts/predecessor-compression-of-local-square-codes.md.

No floating-point logarithms. Costs are products, their binary floors use
bit_length, and the stopping test squares the product. Index 0 denotes time.
"""

from collections import Counter, defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, permutations, product
from math import prod
from random import Random


@lru_cache(maxsize=65536)
def prime_data(d, p):
    assert d
    v = 0
    while d % p == 0:
        v += 1
        d //= p
    square = d % 8 == 1 if p == 2 else pow(d, (p - 1) // 2, p) == 1
    return v, bool(v % 2 or not square)


@lru_cache(maxsize=512)
def direct_squares(q):
    return {a * a % q for a in range(q)}


def modular_square(d, p, k):
    # Independent finite-ring test. Do not call the test for Q_p.
    q = p**k
    u = d % q
    if not u:
        return True
    while u % (p * p) == 0:
        u //= p * p
        k -= 2
    if u % p == 0:
        return False
    if p == 2:
        return u % (1 << min(k, 3)) == 1
    return u % p in direct_squares(p)


def check(n, primes, points, reduction_order, counts):
    assert len(set(points)) == len(points) >= 2
    assert all(0 <= x < n for x in points)
    bases = (2,) + primes
    axes = tuple(range(len(bases)))
    counts["sets"] += 1
    counts["points"] += len(points)

    def digit(x, j, t):
        if j == 0:
            return ((x << (t + 1)) // n) & 1
        return x // bases[j]**t % bases[j]

    def price(v):
        assert min(v) >= 0
        return prod(b**h for b, h in zip(bases, v))

    edges = {}
    for y, x in permutations(points, 2):
        t = 0
        while (y << (t + 1)) // n == (x << (t + 1)) // n:
            t += 1
        v, bad = zip((t, x < y), *(prime_data(x - y, p) for p in primes))
        assert any(bad) and price(v) <= n
        edges[y, x] = v, bad
        counts["directed_edges"] += 1

    def covered(y, x, T):
        v, bad = edges[y, x]
        return any(bad[j] and v[j] <= T[j] for j in axes)

    groups = defaultdict(list)
    details = {}
    for x in points:
        incoming = [y for y in points if x != y]
        T = [n.bit_length()] * len(axes)
        # Holding all other coordinates fixed, compute the smallest legal
        # threshold in each coordinate in the requested order.
        for j in reduction_order:
            T[j] = -1
            T[j] = max((edges[y, x][0][j] for y in incoming
                        if not covered(y, x, T)), default=-1)
        assert all(covered(y, x, T) for y in incoming)
        chosen = {}
        for i in axes:
            if T[i] == -1:
                continue
            lowered = list(T)
            lowered[i] -= 1
            candidates = [y for y in incoming if not covered(y, x, lowered)]
            assert candidates
            y = min(candidates, key=lambda z: (price(edges[z, x][0]), z))
            assert edges[y, x][1][i] and edges[y, x][0][i] == T[i]
            chosen[i] = y
        counts["time_thresholds"] += int(0 in chosen)
        costs = {i: price(edges[y, x][0]) for i, y in chosen.items()}
        heavy = [i for i in chosen if costs[i]**2 >= n]
        weights = [(n.bit_length() + len(axes)).bit_length() * 3 +
                   (5 if j and b == 2 else 1) * (b - 1).bit_length()
                   for j, b in enumerate(bases)]

        def scan(order):
            maxima = [-1] * len(axes)
            records, steps = [], []
            bill = 0
            for i in order:
                steps.append(i)
                v = edges[chosen[i], x][0]
                for j, h in enumerate(v):
                    if h <= maxima[j]:
                        continue
                    maxima[j] = h
                    radius = 2 if j and bases[j] == 2 else 0
                    digits = tuple(digit(x, j, z) for z in
                                   range(max(0, h - radius), h + radius + 1))
                    records.append((i, j, h, digits))
                    bill += weights[j]
                if price(maxima)**2 >= n:
                    break
            return bill, tuple(steps), tuple(records), tuple(maxima)

        orders = [(heavy[0],)] if heavy else permutations(chosen)
        bill, order, records, maxima = min(scan(s) for s in orders)
        harmonic = sum(Fraction(1, j) for j in range(1, len(chosen) + 1))
        assert bill <= sum(weights) * harmonic
        H = price(maxima)
        assert H <= n
        if H**2 < n:
            assert all(h >= t for h, t in zip(maxima, T))
        counts["multistep_points"] += int(len(order) > 1)
        counts["later_predecessors"] += sum(chosen[i] > x for i in order)
        counts["unrecorded_positions"] += len(order) * len(axes) - len(records)
        lengths, extra = [], []
        for j in axes[1:]:
            h = maxima[j] + (3 if bases[j] == 2 else 1)
            if h % 2:
                extra.append((j, digit(x, j, h)))
                h += 1
            lengths.append(h)
        Q = prod(p**h for p, h in zip(primes, lengths))
        B = 1 << (maxima[0] + 1)
        assert H <= B * Q <= 8 * prod(primes)**2 * H
        key = (tuple(T), tuple((i, costs[i].bit_length() - 1) for i in order),
               records, tuple(extra))
        groups[key].append(x)
        box = (x % Q, x * B // n)
        details[x] = (H, Q, B, tuple(lengths), box, chosen, maxima)

    for key, group in groups.items():
        counts["classes"] += 1
        counts["multipoint_classes"] += int(len(group) > 1)
        counts["max_class"] = max(counts["max_class"], len(group))
        H, Q, B, lengths = details[group[0]][:4]
        cells = defaultdict(list)
        for x in group:
            assert details[x][:4] == (H, Q, B, lengths)
            cells[details[x][4]].append(x)
        counts["multibox_classes"] += int(len(cells) > 1)
        for cell in cells.values():
            counts["repeated_boxes"] += int(len(cell) > 1)
            if H**2 < n or Q * B >= n:
                assert len(cell) == 1
            assert (max(cell) - min(cell)) // Q < (n + Q * B - 1) // (Q * B)
            for x, z in combinations(sorted(cell), 2):
                assert any(prime_data((z - x) // Q, p)[1] for p in primes)
        for x, z in permutations(group, 2):
            counts["same_color_comparisons"] += 1
            counts["same_color_with_two"] += int(2 in primes)
            left, right = details[x][4], details[z][4]
            ok = all(modular_square(z - x, p, h) for p, h in zip(primes, lengths))
            if Q <= 2048:
                assert ok == ((z - x) % Q in direct_squares(Q))
            if not ok or right[1] < left[1]:
                continue
            # Verify each inference of the composition argument separately.
            counts["composition_pairs_with_two"] += int(2 in primes)
            counts["multistep_composition_pairs"] += int(len(key[1]) > 1)
            f, bad_f = edges[x, z]
            maxima = details[x][-1]
            assert all(not bad_f[j] or f[j] > maxima[j] for j in axes)
            for i, rank in key[1]:
                counts["composition_steps"] += 1
                y = details[x][5][i]
                assert y != z
                e, bad_e = edges[y, x]
                v, bad = edges[y, z]
                for j in axes:
                    gap = 3 if j and bases[j] == 2 else 1
                    assert abs(e[j] - f[j]) >= gap
                    assert v[j] == min(e[j], f[j])
                    assert bad[j] == (bad_e[j] if e[j] < f[j] else bad_f[j])
                lowered = list(key[0])
                lowered[i] -= 1
                assert not covered(y, z, lowered)
                assert price(v).bit_length() - 1 >= rank
                assert all(t > h for t, h in zip(f, e))
            assert left == right


def run():
    rng = Random(207351)
    stats = Counter()
    for primes in [(2,), (3,), (5,), (2, 3), (2, 5), (3, 7), (2, 3, 5)]:
        axes = tuple(range(len(primes) + 1))
        # Enumerate all legal subsets of the 11-point interval of size >= 2.
        allowed = {d for d in range(1, 11) if any(prime_data(d, p)[1] for p in primes)}
        for mask in range(1 << 11):
            points = tuple(x for x in range(11) if mask >> x & 1)
            if len(points) >= 2 and all(z-x in allowed for x, z in combinations(points, 2)):
                check(11, primes, points, axes, stats)
        # Probe nonmaximal and asymmetric threshold choices.
        for trial in range(12):
            n = rng.randrange(55, 201)
            points = []
            for x in rng.sample(range(n), n):
                if all(any(prime_data(abs(x-y), p)[1] for p in primes) for y in points):
                    points.append(x)
            if len(points) >= 2:
                check(n, primes, points, rng.sample(axes, len(axes)), stats)

    cantor = [sum(d * 25**i for i, d in enumerate(word))
              for word in product((0, 2), repeat=7)]
    for primes in [(5,), (2, 5), (3, 5)]:
        check(25**7, primes, cantor, tuple(range(len(primes)+1)), stats)

    # Four local points can survive in two repeated boxes. The 5-adic
    # predecessor exceeds the scan threshold, leaving deeper 13-adic
    # obstructions to handle inside each box. Pick shifts in integer CRT
    # classes making 2-adic first-difference positions agree as well.
    for primes in [(5, 13), (5, 13, 2)]:
        D = 5**16 * 13**3 * (2 if 2 not in primes else 16 * 37)
        s = 8 * D // 5**14
        while (s % 5 != 2 or prime_data(s * 5**14, 13)[1] or
               (2 in primes and s % 8 != 1)):
            s += 1
        A = 5**14 * s
        check(3 * A // 2, primes, [0, D, A, A + D],
              (0, 1, 2) if 2 not in primes else (0, 3, 1, 2), stats)

    # Two light pivots at distinct primes must both be scanned to reach
    # sqrt(n). The close pair 0,D remains together, exercising the second
    # step with unrecorded coordinates, including 2 and time.
    primes = (5, 17, 13, 29, 2)
    a, b = 31, 17
    n = 5**(3*a)
    step = 5**(a+1) * 17**(b+1) * 13**3 * 29**2 * 16
    D = step
    while D % 13**4 == 0 or any(prime_data(D, p)[1] for p in (5, 17, 29)):
        D += step
    points = [0, D]
    for j, (p, h) in enumerate([(5, a), (17, b), (13, 3)]):
        # CRT, with all other odd-prime axes accepting either orientation.
        unit = 2 if p == 13 and D // 13**3 % 13 == 1 else 1
        congruences = [(p**(h+1), unit * p**h), (29**2, 1 + 29*j), (8, 1)]
        congruences += [(q, 1) for q in (5, 17, 13) if q != p]
        period = prod(q for q, _ in congruences)
        y = sum(v * (period // q) * pow(period // q, -1, q)
                for q, v in congruences) % period
        points.append(y + (3*n // (4*period)) * period)
    check(n, primes, points, (0, 5, 1, 2, 3, 4), stats)

    for name in ["multibox_classes", "same_color_with_two", "repeated_boxes",
                 "composition_steps", "unrecorded_positions", "time_thresholds",
                 "composition_pairs_with_two", "multistep_composition_pairs"]:
        assert stats[name] > 0, name
    for name, value in sorted(stats.items()):
        print(f"{name}={value}")


if __name__ == "__main__":
    run()
