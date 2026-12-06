"""Compare exact middle-digit slice repairs on three square-conflict graphs."""

from collections import Counter, defaultdict
from functools import cache
from itertools import combinations
from math import isqrt

from check_stable_thin_wing_square_cuts import exact_intervals


def max_weight_independent(vertices, weights, conflict):
    adjacency = [0] * len(vertices)
    for left, right in combinations(range(len(vertices)), 2):
        if conflict(vertices[left], vertices[right]):
            adjacency[left] |= 1 << right
            adjacency[right] |= 1 << left

    @cache
    def capacity(remaining):
        if not remaining:
            return 0
        vertex = (remaining & -remaining).bit_length() - 1
        rest = remaining ^ (1 << vertex)
        return max(capacity(rest), weights[vertex] + capacity(rest & ~adjacency[vertex]))

    return capacity((1 << len(vertices)) - 1)


def root_differences(modulus, root_limit):
    positive = {root * root % modulus for root in range(1, root_limit + 1)}
    return positive | {-residue % modulus for residue in positive}


def point_conflict(left, right):
    difference = abs(left - right)
    return isqrt(difference) ** 2 == difference


def check_exact_middle_slices(capacities, hosts):
    cases = slice_count = restricted_gains = point_gains = 0
    best_restricted = best_point = (0, ())
    for width in range(16, len(hosts)):
        for low_root in (2, 3, 4):
            low_base = low_root ** 2
            for middle_root in (2, 3, 4):
                middle_base = middle_root ** 2
                if low_base * middle_base > width:
                    continue
                high_length = (width + low_base * middle_base - 1) // (low_base * middle_base)
                compressed_width = low_base * high_length
                if compressed_width > width:
                    continue
                root_limit = isqrt(compressed_width - 1)
                full = root_differences(low_base, low_base)
                restricted = root_differences(low_base, root_limit)
                assert restricted <= full
                slices = defaultdict(set)
                for point in hosts[width]:
                    half, low = divmod(point, low_base)
                    high, middle = divmod(half, middle_base)
                    slices[middle].add(low + low_base * high)
                for middle, compressed in sorted(slices.items()):
                    weights = Counter(x % low_base for x in compressed)
                    low_labels = sorted(weights)
                    low_weights = [weights[x] for x in low_labels]
                    full_size = max_weight_independent(
                        low_labels, low_weights, lambda x, y: (y - x) % low_base in full
                    )
                    restricted_size = max_weight_independent(
                        low_labels, low_weights, lambda x, y: (y - x) % low_base in restricted
                    )
                    point_size = max_weight_independent(
                        sorted(compressed), [1] * len(compressed), point_conflict
                    )
                    assert full_size <= restricted_size <= point_size <= capacities[compressed_width]
                    assert max(low_weights) <= capacities[high_length]
                    mask = hosts[compressed_width]
                    translate_sizes = [
                        sum(x + shift in compressed for x in mask)
                        for shift in range(1 - compressed_width, compressed_width)
                    ]
                    assert sum(translate_sizes) == len(compressed) * len(mask)
                    assert max(translate_sizes) <= point_size
                    restricted_gains += restricted_size > full_size
                    point_gains += point_size > restricted_size
                    details = (width, low_base, middle_base, middle, full_size, restricted_size,
                               point_size, tuple(sorted(compressed)))
                    best_restricted = max(best_restricted, (restricted_size - full_size, details))
                    best_point = max(best_point, (point_size - restricted_size, details))
                    slice_count += 1
                cases += 1
    return cases, slice_count, restricted_gains, point_gains, best_restricted, best_point


def check_fibre_blowups():
    cases = 0
    for modulus in (4, 9, 16, 25, 49, 64):
        for high_length in (1, 2, 3, 7):
            width = modulus * high_length
            root_limit = isqrt(width - 1)
            allowed = root_differences(modulus, root_limit)
            for left, right in combinations(range(width), 2):
                if not point_conflict(left, right):
                    continue
                if (right - left) % modulus:
                    assert (right - left) % modulus in allowed
                else:
                    assert point_conflict(left // modulus, right // modulus)
                cases += 1
    return cases


if __name__ == "__main__":
    capacities, exact_hosts = exact_intervals(75)
    print("exact hosts, slices, restricted gains, individual-point gains, and best examples:")
    print(check_exact_middle_slices(capacities, exact_hosts))
    print("actual square edges covered by a low label or same-label fibre:", check_fibre_blowups())
