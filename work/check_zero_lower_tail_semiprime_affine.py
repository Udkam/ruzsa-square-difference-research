"""Actual long-3p affine edges and whole-seed valuation/phase guards."""

from collections import Counter, defaultdict
from itertools import combinations
from math import isqrt

from check_first_square_capacity_increment import clique_search


def positive_square(n):
    return n > 0 and isqrt(n) ** 2 == n


def prime(n):
    return n > 1 and not any(n % d == 0 for d in range(2, isqrt(n) + 1))


def main():
    n, q = 23, 10
    width = q * q * n
    initial = [0, 2, 5, 7, 10, 12, 15, 17, 20, 22]
    _, _, extendable = clique_search(n)
    assert len(initial) == 10 and not extendable((1 << n) - 1, 11)
    assert not any(positive_square(y - x) for x, y in combinations(initial, 2))
    low = [q * q * value for value in initial]

    digits = [i + 5 * j for i in (0, 2) for j in range(5)]
    high = sorted({a + 25 * b + 625 * c for a in digits for b in digits for c in digits
                   if a + 25 * b + 625 * c < width})
    assert not any(positive_square(y - x) for x, y in combinations(high, 2))
    selected = []
    for x, y in combinations(high, 2):
        gap = y - x
        p, remainder = divmod(gap, 3)
        if width <= 4 * gap <= 3 * width and remainder == 0 and p % 4 == 3 and prime(p):
            selected.append((x, y))
    high_multiplicity = Counter(y - x for x, y in selected)
    assert len(high_multiplicity) == 13 and len(selected) == 224

    low_multiplicity = Counter(a_prime - a for a in low for a_prime in low)
    edge_counts = Counter()
    residue_lower_bound = 0
    for h, high_count in high_multiplicity.items():
        roots = defaultdict(list)
        for r in range(h):
            roots[r * r % h].append(r)
        for d, low_count in low_multiplicity.items():
            lower = isqrt(width * h + d)
            lower += lower**2 < width * h + d
            upper = isqrt(16 * width * h + d)
            roots_of_d = roots[d % h]
            assert upper - lower + 1 >= h
            residue_lower_bound += high_count * low_count * len(roots_of_d)
            for r0 in roots_of_d:
                for r in range(lower + (r0 - lower) % h, upper + 1, h):
                    m = (r * r - d) // h
                    assert width <= m <= 16 * width and r * r == m * h + d
                    edge_counts[m] += high_count * low_count
    assert sum(edge_counts.values()) == 77322 >= residue_lower_bound
    assert len(edge_counts) == 1224

    allowed = {m for m in range(width, 16 * width + 1)
               if all(m % ell != 0 or m % (ell * ell) == 0 for ell in (2, 5))}
    assert len(allowed) == 21736 and set(edge_counts) <= allowed
    for m in (width, width + 1, width + 2, 5028, 16 * width):
        direct_count = sum(positive_square(m * (y - x) + a_prime - a)
                           for x, y in selected for a in low for a_prime in low)
        assert direct_count == edge_counts[m]
        phase = {b: (2 - m) * b % 4 for b in high}
        assert all(m * x + phase[x] + max(low) < m * y + phase[y] for x, y in zip(high, high[1:]))
        assert not any(positive_square(m * (y - x) + phase[y] - phase[x] + a_prime - a)
                       for x, y in selected for a in low for a_prime in low)
    for coefficient in range(4):
        phase = {b: (2 - coefficient) * b % 4 for b in high}
        assert all((coefficient * (y - x) + phase[y] - phase[x]) % 4 == 2 for x, y in selected)

    total_slopes = 15 * width + 1
    print(f'{len(initial)} points retained from a true width-{n} exact low seed; '
          f'{len(high)} legal high points, {len(selected)} selected high pairs in {len(high_multiplicity)} gaps.')
    print(f'{sum(edge_counts.values())} unshifted true edges across {total_slopes} coefficients; '
          f'{total_slopes - len(edge_counts)} zero counts.')
    print('Modulo-four row phases remove every selected edge for all four coefficient residues.')


if __name__ == '__main__':
    main()
