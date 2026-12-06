"""Verify exact cage-slack reassembly and the complete local residue rule."""

from collections import Counter
from itertools import combinations, islice
from math import isqrt

from check_first_square_capacity_increment import clique_search
from check_record_middle_digit_roots import capacities_from_ends, points


def legal(values):
    ordered = sorted(values)
    assert len(ordered) == len(set(ordered))
    return all(isqrt(right - left) ** 2 != right - left for left, right in combinations(ordered, 2))


def safe_residues(occupied, prime):
    modulus = prime ** 2
    squares = {x ** 2 % modulus for x in range(modulus)}
    low_squares = {x ** 2 % prime for x in range(prime)}
    low_occupied = {x % prime for x in occupied}
    direct = {
        z for z in range(modulus)
        if all((z - x) % modulus not in squares and (x - z) % modulus not in squares for x in occupied)
    }
    compressed = {
        z for z in range(modulus)
        if z not in occupied
        and all(
            (z - x) % prime not in low_squares and (x - z) % prime not in low_squares
            for x in low_occupied
            if x != z % prime
        )
    }
    assert direct == compressed
    return direct


if __name__ == "__main__":
    adjacency, cliques, extendable = clique_search(34)
    capacities = capacities_from_ends(34, adjacency, extendable)
    assert capacities[26] == capacities[34] == 10
    length, prime, first_stride, second_stride = 136, 3, 9, 4
    modulus = prime ** 2
    first = []
    for residue in (0, 3, 6):
        cage = (length - 1 - residue) // first_stride + 1
        maximum = next(cliques((1 << cage) - 1, capacities[cage]))
        first.extend(residue + first_stride * value for value in points(maximum))
    assert legal(first)

    second = [
        (residue, points(mask))
        for residue, mask in zip((0, 2), islice(cliques((1 << 26) - 1, capacities[26]), 2))
    ]
    occupied_counts = Counter(x % modulus for x in first)
    candidates = sorted((0, 3, 6), key=occupied_counts.__getitem__)
    sizes = []
    for count in (1, 2, 3):
        freed = set(candidates[:count])
        kept = [x for x in first if x % modulus not in freed]
        assert (len(first) - len(kept)) * len(candidates) <= count * len(first)
        assert freed <= safe_residues({x % modulus for x in kept}, prime)
        second_sizes = []
        for residue, template in second:
            choices = [
                [residue + second_stride * (x + shift) for x in template
                 if (residue + second_stride * (x + shift)) % modulus in freed]
                for shift in range(modulus)
            ]
            assert sum(map(len, choices)) == count * len(template)
            best = max(choices, key=len)
            kept.extend(best)
            second_sizes.append(len(best))
        assert all(0 <= x < length for x in kept)
        assert legal(kept)
        sizes.append((count, len(kept) - sum(second_sizes), *second_sizes))

    checked = maximal_full_saturation = 0
    for p in (5, 13, 17):
        low_squares = {r * r % p for r in range(p)}
        signed_nonsquares = {
            x for x in range(p)
            if x not in low_squares and (-x) % p not in low_squares
        }
        for count in range(1, 4):
            for low_digits in combinations(range(p), count):
                all_lifts = {x + p * digit for x in low_digits for digit in range(p)}
                local = safe_residues(all_lifts, p)
                checked += 1
                if all((b - a) % p in signed_nonsquares for a, b in combinations(low_digits, 2)):
                    missing_lift = min(all_lifts)
                    assert missing_lift in safe_residues(all_lifts - {missing_lift}, p)
                    checked += 1
                    if not local:
                        maximal_full_saturation += 1
    assert maximal_full_saturation > 0
    print("Cleared lifts and retained first/second counts", sizes)
    print("Checked residue tables, maximal full-saturation palettes", checked, maximal_full_saturation)
