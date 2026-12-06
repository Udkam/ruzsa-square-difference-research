from collections import Counter
from math import isqrt

from check_stable_thin_wing_square_cuts import exact_intervals, maximum_matching


def square(value):
    return isqrt(value) ** 2 == value


def two_layers(points, shift):
    return {
        left: {right for right in points if square(abs(right + shift - left))}
        for left in points
    }


def path_covers(points, edges, modulus):
    counts = []
    for residue in range(modulus):
        domain = {x for x in points if x % modulus == residue}
        within = {a: edges[a] & domain for a in domain}
        counts.append(len(domain) - len(maximum_matching(within)))
    return counts


def modular_cut(left, right, modulus, squares):
    left_count = Counter(x % modulus for x in left)
    right_count = Counter(x % modulus for x in right)
    costs = []
    for mask in range(1 << modulus):
        source = {a for a in range(modulus) if mask >> a & 1}
        targets = {(a + s) % modulus for a in source for s in squares}
        omitted_left = sum(count for a, count in left_count.items() if a not in source)
        reached_right = sum(count for b, count in right_count.items() if b in targets)
        costs.append(omitted_left + reached_right)
    return min(costs)


def check_exact_intervals(capacities, hosts):
    comparisons = cuts = 0
    for width in range(8, 81):
        points = hosts[width]
        for shift in range(1, min(8, len(capacities) - width)):
            delta = capacities[width + shift] - capacities[width]
            edges = two_layers(points, shift)
            matching = maximum_matching(edges)
            assert len(matching) >= len(points) - delta
            for modulus in (3, 5, 7, 11):
                squares = {r * r % modulus for r in range(modulus)}
                if shift % modulus in squares:
                    continue
                for a in points:
                    assert all(a > b + shift for b in edges[a] if a % modulus == b % modulus)
                cover = path_covers(points, edges, modulus)
                for size in range(1, modulus + 1):
                    budget = sum(cover[:size]) - delta
                    assert sum(a % modulus < size and a % modulus != b % modulus for a, b in matching) >= budget
                    assert sum(b % modulus < size and a % modulus != b % modulus for a, b in matching) >= budget
                    comparisons += 1
                if modulus > 7 or width % 4:
                    continue
                for cut in range(0, width + shift + 1):
                    left = {x for x in points if x < cut}
                    right = {x + shift for x in points if x + shift >= cut}
                    gain = len(left) + len(right) - len(points)
                    assert modular_cut(left, right, modulus, squares) >= gain - delta
                    cuts += 1
    return comparisons, cuts


def check_fixture(capacities):
    points = {1, 3, 6, 8, 11, 13, 16, 18, 21, 23, 51, 53, 56, 58, 61, 63, 66, 68, 71, 73}
    assert len(points) == capacities[74] == capacities[76] == 20
    assert not any(square(a - b) for a in points for b in points if a > b)
    shift = 2
    modulus = 11
    edges = two_layers(points, shift)
    assert sum(path_covers(points, edges, modulus)) == len(points)
    matching = maximum_matching(edges)
    assert len(matching) == len(points)
    assert all(a % modulus != b % modulus for a, b in matching)
    windows = range(74 + shift + 1)
    assert max(sum(cut - shift <= a < cut for a in points) for cut in windows) == 1
    assert sum(
        max(sum(cut - shift <= a < cut and a % modulus == residue for a in points)
            for cut in windows)
        for residue in range(modulus)
    ) == 10


def check_modular_obstructions():
    checked = 0
    for prime in (3, 7, 11):
        seed = (0, 2, 5)
        modulus = prime * prime
        points = {prime * r + modulus * x for r in range(prime) for x in seed}
        assert not any(square(a - b) for a in points for b in points if a > b)
        signed_squares = {sign * r * r % modulus for r in range(modulus) for sign in (-1, 1)}
        positive_prime_squares = {r * r % prime for r in range(prime)}
        for shift in range(1, modulus + 1):
            modular = {
                a: {b for b in points if (b + shift - a) % modulus in signed_squares}
                for a in points
            }
            assert len(maximum_matching(modular)) == len(points)
            if shift % prime not in positive_prime_squares:
                assert len(maximum_matching(two_layers(points, shift))) < len(points)
            checked += 1
    return checked


if __name__ == "__main__":
    capacities, hosts = exact_intervals(85)
    comparisons, cuts = check_exact_intervals(capacities, hosts)
    check_fixture(capacities)
    print(f"{comparisons} genuine exact-host group budgets and {cuts} directed modular cuts")
    print("D(74) = D(76) = 20, all 20 matching edges cross classes, separate cut budgets sum to 10")
    print(f"{check_modular_obstructions()} planted signed-modular perfect matching checks")
