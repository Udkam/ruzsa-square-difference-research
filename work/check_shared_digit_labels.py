"""Check shared labels in actual square-difference-free integers at every cut."""

from collections import Counter
from itertools import combinations, product
from math import isqrt, log

from check_first_square_capacity_increment import clique_search
from check_record_middle_digit_roots import capacities_from_ends, points as points_from_mask


DIGITS = tuple(5 * i + unit for i in range(5) for unit in (0, 2))


def words(length):
    return sorted(
        sum(digit * 25**index for index, digit in enumerate(word))
        for word in product(DIGITS, repeat=length)
    )


def is_square_free(points):
    return all(isqrt(y - x) ** 2 != y - x for x, y in combinations(sorted(points), 2))


def component_sizes(points, radix):
    left = {}
    right = {}
    for point in points:
        high, low = divmod(point, radix)
        left.setdefault(low, set()).add(high)
        right.setdefault(high, set()).add(low)
    unseen = set(left)
    sizes = []
    while unseen:
        pending = [unseen.pop()]
        visited_right = set()
        edges = 0
        while pending:
            low = pending.pop()
            edges += len(left[low])
            for high in left[low] - visited_right:
                visited_right.add(high)
                neighbors = right[high] & unseen
                pending.extend(neighbors)
                unseen.difference_update(neighbors)
        sizes.append(edges)
    return tuple(sorted(sizes))


def check(source, width, length, margin, group_count):
    radix = 25**margin
    prefix_weight = 25 ** (length - margin)
    assert max(source) < width // radix and is_square_free(source)
    prefix_counts = Counter(u // prefix_weight for u in source)
    assert max(prefix_counts.values()) * group_count <= len(source)
    loads = [0] * group_count
    prefix_label = {}
    for prefix, count in sorted(prefix_counts.items()):
        group = min(range(group_count), key=loads.__getitem__)
        loads[group] += count
        prefix_label[prefix] = group
    tags = words(margin)
    low_label = {tag: index % group_count for index, tag in enumerate(tags)}
    points = sorted(
        tag + radix * u
        for u in source
        for tag in tags
        if low_label[tag] == prefix_label[u // prefix_weight]
    )
    assert len(set(points)) == len(points) == len(source) * len(tags) // group_count
    assert max(points) < width and is_square_free(points)
    label = {point: low_label[point % radix] for point in points}
    assert all(label[point] == prefix_label[point // 25**length] for point in points)

    joined = sorted(set(points) | {tags[0] + radix * u for u in source})
    assert len(joined) <= len(points) + len(source) and is_square_free(joined)
    assert component_sizes(joined, radix) == (len(joined),)
    for cut in range(margin, length + 1):
        assert len(component_sizes(joined, 25**cut)) == len(component_sizes(source, 25 ** (cut - margin)))

    checks = 0
    for chosen in (points, points[::3], points[1::7], points[: len(points) // 2]):
        responsibilities = Counter(label[point] for point in chosen)
        assert max(responsibilities.values()) * group_count <= 2 * len(points)
        entropy = sum(count * log(len(chosen) / count) for count in responsibilities.values()) / len(chosen)
        for cut in range(margin, length + 1):
            power = 25**cut
            lower = {}
            upper = {}
            counts = Counter()
            for point in chosen:
                high, low = divmod(point, power)
                assert lower.setdefault(low, label[point]) == label[point]
                assert upper.setdefault(high, label[point]) == label[point]
                counts[low, high] += 1
            low_counts = Counter(point % power for point in chosen)
            high_counts = Counter(point // power for point in chosen)
            mutual_information = sum(
                count * log(count * len(chosen) / (low_counts[low] * high_counts[high]))
                for (low, high), count in counts.items()
            ) / len(chosen)
            assert mutual_information + 1e-12 >= entropy
            checks += 1
    return len(points), checks


def check_true_records():
    n = 102
    adjacency, cliques, extendable = clique_search(n)
    capacities = capacities_from_ends(n, adjacency, extendable)
    expected = {
        73: (20, {(8, 12): 12}),
        102: (25, {(6, 8, 11): 5, (7, 7, 11): 5, (5, 9, 11): 10}),
    }
    for width, (size, profile) in expected.items():
        assert capacities[width] == size
        assert all(size**5 * u**3 > capacities[u]**5 * width**3 for u in range(1, width))
        hosts = (points_from_mask(mask) for mask in cliques((1 << width) - 1, size))
        assert Counter(component_sizes(host, 9) for host in hosts) == profile


if __name__ == "__main__":
    assert check(words(2), 25**3, 2, 1, 10) == (100, 8)
    sparse_seed = (0, 2, 5, 7)
    arbitrary_source = [25**2 * digit + point for digit in DIGITS for point in sparse_seed]
    assert check(arbitrary_source, 25**5 + 137, 4, 2, 10) == (400, 12)
    window_count = 0
    for length in range(2, 42):
        for margin in range(1, length // 2 + 1):
            for window in range(margin, length - margin + 2):
                for start in range(length + margin - window + 1):
                    assert margin <= start <= length or margin <= start + window <= length
                    window_count += 1
    check_true_records()
    print(f"Verified 500 integer points, 20 fibre/entropy checks, and {window_count} cut pairs.")
    print("Verified connectivity under the added fibre and the disconnected cut in 32 exact hosts.")
