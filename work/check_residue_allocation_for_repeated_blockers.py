"""Check modular allocation for exact three-blocker sites and fixed root gaps."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, islice, product
from math import isqrt

from check_first_square_capacity_increment import clique_search
from check_record_middle_digit_roots import capacities_from_ends, points, square_edges
from check_three_window_square_blockers import is_square_distance


def old_blocker_profiles(host, width, cuts):
    actual = []
    for y in range(width):
        if y in host:
            continue
        blockers = [a for a in host if is_square_distance(y, a)]
        groups = Counter(0 if a < cuts[0] else 1 if a < cuts[1] else 2 for a in blockers)
        if len(blockers) != 3 or groups != {0: 1, 1: 1, 2: 1}:
            continue
        x = blockers[-1]
        actual.append((x, y, isqrt(abs(y - x)), 1 if y > x else -1))
    return actual


def check_allocations(samples, prime, alphabet, group_size):
    row_checks = same_digit = nonempty = 0
    groups = defaultdict(list)
    for x, y, r, sign in samples:
        a = r % prime
        if not a:
            continue
        c, u = x % prime, x // prime % prime
        if c not in alphabet:
            continue
        v = y // prime % prime
        groups[sign, a, u // group_size].append((x, y, r, c, u, v))
    for (_, _, packet), rows in groups.items():
        start = packet * group_size
        digits = range(start, min(prime, start + group_size))
        owners = Counter(x for x, *_ in rows)
        assert max(r for _, _, r, *_ in rows) - min(r for _, _, r, *_ in rows) < prime * prime
        total = sample_count = 0
        for assignment in product(digits, repeat=prime):
            kept = [row for row in rows if assignment[row[-1]] == row[-2]]
            for first, second in combinations(kept, 2):
                x, y, r, c, _, v = first
                xx, yy, rr, cc, _, vv = second
                assert y != yy and not is_square_distance(y, yy)
                if c == cc and v == vv:
                    assert r == rr and (x - xx) % (prime * prime) == 0
                    same_digit += 1
            count_by_owner = Counter(x for x, *_ in kept)
            total += sum(max(0, k - 1) for k in count_by_owner.values())
            sample_count += 1
            nonempty += len(kept) >= 2
        assert Fraction(total, sample_count) >= sum(Fraction(m, len(digits)) - 1 for m in owners.values())
        row_checks += sample_count
    return row_checks, same_digit, nonempty


def check_fixed_increments(sign, capacities):
    roots = (1000, 1003, 1005)
    increments = (-2, -8)
    samples = []
    for x, r in product((0, 2), roots):
        y = x + sign * r * r
        anchors = [x - sign * (2 * r * j + j * j) for j in increments]
        samples.append((x, y, r, *anchors))
    old = sorted({point for x, _, _, a, b in samples for point in (x, a, b)})
    assert not square_edges(old)
    old_span = old[-1] - old[0]
    minimum_root = min(isqrt(abs(y - a)) for x, y, _, a, b in samples for a in (x, a, b))
    assert old_span <= minimum_root ** 2
    interval_widths = [max(row[i] for row in samples) - min(row[i] for row in samples) + 1 for i in (0, 3, 4)]
    assert all((interval_widths[0] + local) * minimum_root + old_span * (roots[-1] - roots[0]) < minimum_root ** 2
               for local in interval_widths[1:])
    modulus = 2 * abs(increments[1] - increments[0])
    assert len({(a, b) for _, _, _, a, b in samples}) == len(samples)
    assert len({(b - a) % modulus for _, _, _, a, b in samples}) == 1
    for x, y, r, a, b in samples:
        assert all(is_square_distance(y, old_point) for old_point in (x, a, b))
        assert tuple(isqrt(abs(y - old_point)) - r for old_point in (a, b)) == increments
    assert len(roots) <= capacities[roots[-1] - roots[0] + 1]
    return len(samples)


def check_exact_digit_fixtures(capacities):
    fixtures = (
        (35, (0, 5, 12, 17, 19, 22, 24, 27, 29, 32, 34), ((0, 4, 2, 1), (27, 31, 2, 1)), False),
        (56, (3, 5, 8, 11, 13, 16, 18, 35, 40, 42, 45, 48, 50, 53, 55),
         ((55, 6, 7, -1), (16, 15, 1, -1)), True),
    )
    for width, host, rows, conflict in fixtures:
        assert len(host) == capacities[width] and not square_edges(host)
        assert all(len([a for a in host if is_square_distance(a, y)]) == 3 for _, y, _, _ in rows)
        x, y, r, sign = rows[0]
        xx, yy, rr, ss = rows[1]
        assert (x % 3, y % 9, r % 3, sign) == (xx % 3, yy % 9, rr % 3, ss)
        assert is_square_distance(y, yy) == conflict
        checked, same_digit, coexistence = check_allocations(rows, 3, {x % 3}, 3)
        assert checked == 27
        if conflict:
            assert not same_digit and not coexistence
        else:
            assert same_digit == coexistence == 9


if __name__ == "__main__":
    adjacency, cliques, extendable = clique_search(97)
    capacities = capacities_from_ends(97, adjacency, extendable)
    actual = allocation_checks = same_digit_checks = coexistence_checks = 0
    for width in (35, 40, 57, 63, 73, 91, 97):
        for mask in islice(cliques((1 << width) - 1, capacities[width]), 5):
            host = points(mask)
            for cuts in ((width // 3, 2 * width // 3), (width // 5, 4 * width // 5)):
                samples = old_blocker_profiles(host, width, cuts)
                actual += len(samples)
                for prime, alphabet in ((3, {0}), (3, {1}), (3, {2}), (5, {0, 2})):
                    squares = {value * value % prime for value in range(prime)}
                    assert all((a - b) % prime not in squares and (b - a) % prime not in squares
                               for a, b in combinations(alphabet, 2))
                    if samples:
                        rows, same_digit, nonempty = check_allocations(samples, prime, alphabet, 2)
                        allocation_checks += rows
                        same_digit_checks += same_digit
                        coexistence_checks += nonempty
    print("True rank-three profiles, allocations, equal-digit and compatible pairs",
          actual, allocation_checks, same_digit_checks, coexistence_checks)
    assert actual and allocation_checks and coexistence_checks
    print("Fixed increments, right and left witnesses", check_fixed_increments(1, capacities), check_fixed_increments(-1, capacities))
    check_exact_digit_fixtures(capacities)
    print("Exact equal-digit survival and repair fixtures", 2)
