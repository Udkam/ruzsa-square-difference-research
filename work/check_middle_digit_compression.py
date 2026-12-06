"""Check actual compressed fibres, entropies, and polynomial-width hole examples."""

from collections import Counter, defaultdict
from itertools import combinations, islice
from math import isqrt, log

from check_first_square_capacity_increment import clique_search


def legal(points):
    return all(isqrt(b - a)**2 != b - a for a, b in combinations(sorted(points), 2))


def exact_candidates(limit):
    _, cliques, extendable = clique_search(limit)
    capacities = [0]
    for width in range(1, limit + 1):
        full = (1 << width) - 1
        capacities.append(capacities[-1] + extendable(full, capacities[-1] + 1))
    return capacities, cliques


def separated_masks(width):
    square_residues = {r*r % width for r in range(width)}
    compatible = [
        sum(1 << y for y in range(width) if (x-y) % width not in square_residues
            and (y-x) % width not in square_residues)
        for x in range(width)
    ]

    def choices(remaining, chosen):
        yield chosen
        while remaining:
            bit = remaining & -remaining
            remaining ^= bit
            x = bit.bit_length() - 1
            yield from choices(remaining & compatible[x], chosen | bit)

    return list(choices((1 << width) - 1, 0))


def entropy(counts):
    size = sum(counts)
    return sum((c / size) * log(size / c) for c in counts)


def check_fibres():
    capacities, cliques = exact_candidates(42)
    independent = {m: separated_masks(m) for m in (1, 4, 9, 16)}
    hosts = systems = fibres = uncensored = 0
    for n in range(7, 43):
        masks = islice(cliques((1 << n) - 1, capacities[n]), 20)
        for mask in masks:
            a = [i for i in range(n) if mask >> i & 1]
            hosts += 1
            for m, allowed in independent.items():
                alpha = max(c.bit_count() for c in allowed)
                for b in (4, 9, 16):
                    fibres_by_y = defaultdict(list)
                    outer, middle = Counter(), Counter()
                    for i in a:
                        z, remainder = divmod(i, m*b)
                        y, x = divmod(remainder, m)
                        fibres_by_y[y].append((x, z))
                        outer[x, z] += 1
                        middle[y] += 1
                    length = m*((n + m*b - 1)//(m*b))
                    cost = h_z_given_y = 0.0
                    for y, fibre in fibres_by_y.items():
                        def selected(c):
                            return sum(c >> x & 1 for x, _ in fibre)

                        best = max(allowed, key=selected)
                        kept = [x + m*z for x, z in fibre if best >> x & 1]
                        assert len(kept) == selected(best)
                        assert len(kept) * m >= len(fibre) * alpha
                        assert max(kept) < length and legal(kept)
                        assert len(kept) <= capacities[length]
                        weight = len(fibre) / len(a)
                        cost += weight * log(len(fibre) / len(kept))
                        h_z_given_y += weight * entropy(list(Counter(z for _, z in fibre).values()))
                        uncensored += not legal([x + m*z for x, z in fibre])
                        fibres += 1
                    info = entropy(list(middle.values())) + entropy(list(outer.values())) - log(len(a))
                    assert info + 1e-10 >= log(len(a) / (capacities[b] * capacities[length])) - cost
                    assert info + 1e-10 >= log(len(a) / (capacities[b] * capacities[m])) - h_z_given_y
                    systems += 1
    assert uncensored > 0
    return hosts, systems, fibres, uncensored


def bad_center(center, low_width):
    return isqrt(center + low_width - 1) > isqrt(center - low_width)


def check_polynomial_hole():
    capacities, cliques = exact_candidates(32)
    reports = []
    for m in (4, 16, 36, 64):
        w = m // 2
        limit = (6*m + 2)*w + m
        roots = set(range(limit, 2*limit))
        for d in range(1, w):
            if isqrt(d)**2 == d:
                continue
            bad = {q for q in range(limit, 2*limit) if bad_center(m*q*q*d, m)}
            assert len(bad) <= 6*m + 1
            roots.difference_update(bad)
        q = min(roots)
        r_mask = next(cliques((1 << w) - 1, capacities[w]))
        r = [i for i in range(w) if r_mask >> i & 1]
        original = [z + x + m*q*q*z for z in range(w) for x in r]
        squeezed = [z + x + m*z for z in range(w) for x in r]
        assert len(set(original)) == len(set(squeezed)) == w*capacities[w]
        assert all((i // m) % (q*q) == 0 for i in original)
        assert legal(original)
        conflicts = sum(isqrt(j-i)**2 == j-i for i, j in combinations(sorted(squeezed), 2))
        reports.append((m, q, len(original), conflicts))
    assert any(conflicts for _, _, _, conflicts in reports)
    return reports


def check_fixed_base_capacity_excess():
    rows = range(8)
    digits = (0, 2, 5, 7)
    original = [65*z + r for z in rows for r in digits]
    squeezed = [17*z + r for z in rows for r in digits]
    assert len(set(original)) == len(set(squeezed)) == 32
    assert legal(original) and all((i // 16) % 4 == 0 for i in original)
    assert max(squeezed) < 128
    _, _, extendable = clique_search(128)
    assert not extendable((1 << 128) - 1, 32)


if __name__ == "__main__":
    print("Exact hosts, digit layouts, guarded slices, unsafe unrestricted slices:", check_fibres())
    print("Hole witnesses (low width, root, points, compressed conflict edges):", check_polynomial_hole())
    check_fixed_base_capacity_excess()
    print("One deleted base-4 digit: 32 compressed labels, certified D(128) <= 31")
