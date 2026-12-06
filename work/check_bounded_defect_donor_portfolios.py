"""Check full-ambient donor portfolios and finite low-degree batch repairs."""

from itertools import combinations, product
from math import isqrt

from check_first_square_capacity_increment import clique_search
from check_record_middle_digit_roots import capacities_from_ends, points


def mask(values):
    return sum(1 << x for x in values)


def legal(values):
    return len(set(values)) == len(values) and all(
        isqrt(right - left) ** 2 != right - left
        for left, right in combinations(sorted(values), 2)
    )


def check_portfolio(adjacency, cliques, exists, capacities):
    early = tuple(cliques((1 << 30) - 1, 10))
    middle = tuple(cliques((1 << 38) - 1, 12))
    end_window = (1 << 73) - 1
    exact = tuple(cliques(end_window, 20))
    near = tuple(cliques(end_window, 19))
    assert tuple(map(len, (early, middle, exact, near))) == (47, 6, 12, 518)
    assert (capacities[30], capacities[34], capacities[38], capacities[73]) == (10, 10, 12, 20)

    combined = 0
    for solution in early + exact:
        combined |= solution & ((1 << 38) - 1)
    assert combined == ((1 << 30) - 1) | (1 << 33)
    assert exists(combined, 10) and not exists(combined, 11)

    for left, contact in product(early, middle):
        required = contact & ~left
        profiles = {required & donor for donor in near}
        leading = [p for p in profiles if not any(p != q and p & ~q == 0 for q in profiles)]
        assert all(p | q != required for p, q in product(leading, repeat=2))

    one_donor = (0, 3, 5, 8, 13, 18, 20, 23, 26, 31, 37, 50, 55, 58, 60, 63, 65, 68, 70)
    assert legal(one_donor) and len([x for x in one_donor if x < 38]) == 11

    triple_early = (7, 9, 12, 14, 17, 19, 22, 24, 27, 29)
    triple_middle = (0, 3, 5, 10, 17, 22, 24, 27, 29, 32, 34, 37)
    triple = (
        (0, 3, 5, 10, 13, 18, 20, 23, 31, 37, 42, 50, 55, 57, 60, 63, 65, 68, 70),
        (1, 3, 6, 11, 16, 21, 24, 29, 34, 48, 51, 53, 56, 58, 61, 63, 66, 68, 71),
        (0, 2, 5, 10, 12, 15, 17, 20, 22, 32, 50, 52, 55, 60, 62, 65, 67, 70, 72),
    )
    assert mask(triple_early) in early and mask(triple_middle) in middle
    assert all(mask(donor) in near for donor in triple)
    assert set(triple_middle).issubset(set(triple_early).union(*triple))

    early18 = (1, 3, 6, 9, 14, 16, 21, 24, 27, 29)
    middle18 = (0, 3, 5, 8, 10, 13, 15, 20, 27, 32, 34, 37)
    assert mask(early18) in early and mask(middle18) in middle
    dem = set(middle18) - set(early18)
    available = end_window
    for x in dem:
        available &= adjacency[x]
    donor18 = next(cliques(available, 18 - len(dem), mask(dem)))
    assert legal(points(donor18)) and set(middle18).issubset(set(early18).union(points(donor18)))

    for contact in (38, 73):
        assert all(capacities[contact] ** 25 * x ** 19 > capacities[x] ** 25 * contact ** 19
                   for x in range(30, contact))
    assert 11 ** 4 * 30 ** 3 < 10 ** 4 * 38 ** 3
    assert 12 ** 25 * 30 ** 19 > 10 ** 25 * 38 ** 19
    return len(early) * len(middle), tuple(points(donor18))


def check_batches(adjacency, cliques, capacities):
    late = set(points(next(cliques((1 << 73) - 1, 20))))
    windows = batch_count = 0
    for width in (9, 12, 20, 38):
        h = width // 3
        template = tuple(points(next(cliques((1 << (width - h)) - 1, capacities[width - h]))))
        for start in range(74 - width):
            current = set(range(start, start + width))
            for degree in (2, 3, 4):
                high = {x for x in current if sum(y != x and not (adjacency[x] >> y & 1) for y in late) > degree}
                shifted = [set(start + offset + x for x in template) - high for offset in range(h + 1)]
                kept = sorted(max(shifted, key=len))
                assert legal(kept)
                assert len(kept) * (h + 1) >= len(template) * (h + 1 - len(high))
                max_deficit = 2 * (degree - 1)
                for index in range(0, len(kept), 2):
                    batch = set(kept[index:index + 2])
                    removed = {y for y in late if any(x != y and not (adjacency[x] >> y & 1) for x in batch)}
                    donor = (late - removed) | batch
                    assert len(late) - len(donor) <= max_deficit
                    assert batch.issubset(donor) and legal(donor)
                    batch_count += 1
                windows += 1
    return windows, batch_count


if __name__ == "__main__":
    adjacency, cliques, exists = clique_search(73)
    capacities = capacities_from_ends(73, adjacency, exists)
    print("Early and intermediate exact pairs, feasible single 18-point donor:",
          check_portfolio(adjacency, cliques, exists, capacities))
    print("Translated window settings and actual batch donors:", check_batches(adjacency, cliques, capacities))
