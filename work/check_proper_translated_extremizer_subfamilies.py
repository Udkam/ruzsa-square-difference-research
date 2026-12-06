from itertools import combinations, islice, product
from math import isqrt

from check_first_square_capacity_increment import clique_search
from check_stable_thin_wing_square_cuts import exact_intervals, maximum_matching


def mask_of(points):
    return sum(1 << point for point in points)


def points_of(mask):
    return {x for x in range(mask.bit_length()) if (mask >> x) & 1}


def union_masks(masks):
    union = 0
    for mask in masks:
        union |= mask
    return union


def square_or_zero(delta):
    distance = abs(delta)
    return isqrt(distance) ** 2 == distance


def fixtures_and_matchings():
    fixtures = [
        (15, 2, {0, 3, 6, 8, 11, 14}, 7, 7),
        (34, 3, {0, 3, 5, 10, 13, 18, 20, 23, 31, 33}, 11, 11),
        (41, 4, {0, 6, 8, 11, 14, 19, 21, 26, 29, 32, 34, 40}, 13, 13),
        (64, 4, {0, 2, 5, 10, 15, 17, 29, 32, 34, 37, 39, 44, 56, 58, 61, 63}, 17, 18),
    ]
    _, cliques, feasible = clique_search(68)
    subfamilies = 0
    matchings = 0
    for n, width, base, combined, widened in fixtures:
        assert max(base) < n
        assert all(not square_or_zero(a - b) for a, b in combinations(base, 2))
        size = len(base)
        assert not feasible((1 << n) - 1, size + 1)
        layers = [mask_of(base) << h for h in range(width + 1)]
        for count in range(1, width + 1):
            for subfamily in combinations(layers, count):
                assert not feasible(union_masks(subfamily), size + 1)
                subfamilies += 1

        for shift in range(1, width + 1):
            edges = {a: [b for b in base if square_or_zero(a - b - shift)] for a in base}
            assert len(maximum_matching(edges)) == size
            matchings += 1

        combined_mask = union_masks(layers)
        witness = points_of(next(cliques(combined_mask, combined)))
        assert len(witness) == combined
        assert not feasible(combined_mask, combined + 1)
        assert feasible((1 << (n + width)) - 1, widened)
        assert not feasible((1 << (n + width)) - 1, widened + 1)
        for h in range(width + 1):
            private = points_of(layers[h] & ~union_masks(layers[:h] + layers[h + 1:]))
            assert len(witness & private) >= combined - size
        print(f"I_{n}, layers 0..{width}: {size} -> {combined}, D({n+width}) = {widened}")
    return subfamilies, matchings


def private_layer_budget():
    capacities, _ = exact_intervals(62)
    _, cliques, feasible = clique_search(62)
    comparisons = 0
    for n in (10, 15, 20, 24, 28, 34, 41, 46, 53):
        base_size = capacities[n]
        for base_mask in islice(cliques((1 << n) - 1, base_size), 4):
            base = points_of(base_mask)
            for root, width in product(range(1, 4), range(2, 8)):
                step = root * root
                widened = n + step * width
                if widened >= len(capacities):
                    continue
                layers = [base_mask << (step * h) for h in range(width + 1)]
                combined = union_masks(layers)
                size = capacities[widened]
                while not feasible(combined, size):
                    size -= 1
                packed = next(cliques(combined, size))
                private_hits = [
                    (packed & layer & ~union_masks(layers[:h] + layers[h + 1:])).bit_count()
                    for h, layer in enumerate(layers)
                ]
                for margin in range(width // 2 + 1):
                    center = range(margin, width - margin + 1)
                    isolated = sum(
                        all(a == b or (a - b) % step or abs(a - b) > margin * step for b in base)
                        for a in base
                    )
                    allowance = isolated * capacities[len(center)]
                    assert sum(private_hits[h] for h in center) <= allowance
                    expected_gain_cap = min(size, allowance) // len(center)
                    assert any(
                        feasible(union_masks(layers[:h] + layers[h + 1:]), size - expected_gain_cap)
                        for h in center
                    )
                    comparisons += 1
    return comparisons


def modular_lift_separation():
    alphabet = [x + 5 * y for x, y in product((0, 2), range(5))]
    checks = 0
    for depth in range(1, 4):
        modulus = 25 ** depth
        codes = sorted(sum(digit * 25 ** i for i, digit in enumerate(digits))
                       for digits in product(alphabet, repeat=depth))
        squares = {x * x % modulus for x in range(modulus)}
        assert len(set(codes)) == 10 ** depth
        for first, second in combinations(codes, 2):
            assert (second - first) % modulus not in squares
            assert (first - second) % modulus not in squares
            checks += 1
    return checks


if __name__ == "__main__":
    subsets, matches = fixtures_and_matchings()
    print(f"{subsets} proper-subfamily capacities, {matches} perfect pairwise matchings")
    print(f"{private_layer_budget()} midpoint private-layer budgets")
    print(f"{modular_lift_separation()} unordered modular label pairs exclude both square directions")
