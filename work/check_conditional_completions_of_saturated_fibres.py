from itertools import combinations, product

from check_first_square_capacity_increment import clique_search


def points(mask):
    return {index for index in range(mask.bit_length()) if mask >> index & 1}


def bitmask(values):
    return sum(1 << value for value in values)


def exact_capacity(exists, universe, low, high):
    for size in range(high, low - 1, -1):
        if exists(universe, size):
            return size
    raise AssertionError("known lower bound rejected")


def verify_case(root, length, small_capacity, global_capacity):
    modulus = root * root
    size = modulus * length
    adjacency, _, exists = clique_search(size)
    _, small_cliques, small_exists = clique_search(length)
    universe = (1 << size) - 1
    small_universe = (1 << length) - 1
    assert small_exists(small_universe, small_capacity)
    assert not small_exists(small_universe, small_capacity + 1)
    assert exists(universe, global_capacity)
    assert not exists(universe, global_capacity + 1)
    seeds = [points(mask) for mask in small_cliques(small_universe, small_capacity)]
    seeds.sort(key=lambda seed: tuple(sorted(seed)), reverse=True)

    def legal(sites):
        return all(adjacency[x] >> y & 1 for x, y in combinations(sites, 2))

    def residual(selections):
        allowed = universe
        for label, seed in selections:
            allowed &= ~bitmask(range(label, size, modulus))
            for quotient in seed:
                allowed &= adjacency[modulus * quotient + label]
        return allowed

    def completion(label, seed):
        return small_capacity + exact_capacity(
            exists, residual([(label, seed)]), 0, global_capacity - small_capacity,
        )

    table = [[completion(label, seed) for label in range(modulus)] for seed in seeds]
    label_pairs = list(combinations(range(modulus), 2))
    for row in table:
        for left, right in label_pairs:
            length_lost = right - left
            tail_capacity = exact_capacity(exists, (1 << length_lost) - 1, 0, length_lost)
            assert abs(row[left] - row[right]) <= tail_capacity
    if root == 2 and length == 16:
        assert seeds == [
            {0, 3, 5, 8, 10, 13, 15},
            {0, 2, 5, 8, 10, 13, 15},
            {0, 2, 5, 7, 10, 13, 15},
            {0, 2, 5, 7, 10, 12, 15},
        ]
        assert table == [[15, 15, 15, 16], [16] * 4, [16] * 4, [16, 15, 15, 15]]
        first = seeds[0]
        good_outside = {0, 5, 8, 13, 20, 50, 53, 58, 61}
        bad_outside = {6, 11, 19, 43, 48, 51, 56, 63}
        assert legal(good_outside) and good_outside <= points(residual([(3, first)]))
        assert legal(bad_outside) and bad_outside <= points(residual([(1, first)]))
        candidate_mask = residual([(1, first)])
        without_three = points(candidate_mask) - {3}
        with_three = points(candidate_mask & adjacency[3])
        covers = (
            ((31, 47, 56), (23, 39, 48), (19, 55), (18, 27, 43),
             (11, 15), (59, 63), (35, 51), (6, 7)),
            ((31, 47, 56), (18, 27, 43), (59, 63), (35, 51),
             (11, 15), (6, 55), (23, 48)),
        )
        for pool, cover in zip((without_three, with_three), covers):
            assert set().union(*map(set, cover)) == pool
            assert all(not legal({a, b}) for group in cover for a, b in combinations(group, 2))
        pronic = {n * (n + 1) for n in range(length) if n * (n + 1) < length}
        all_quotients = set(range(length))
        minus_pronic = [set(a - b for a, b in product(seed, pronic)) for seed in seeds]
        plus_pronic = [set(a + b for a, b in product(seed, pronic)) for seed in seeds]
        plus_one_pronic = [{value + 1 for value in covered} for covered in plus_pronic]
        assert all_quotients - set.intersection(*minus_pronic) == {6, 11, 12, 14}
        assert all_quotients - set.intersection(*plus_one_pronic) == {0, 2, 4, 5, 10}
        assert all_quotients - set.intersection(*plus_pronic) == {1, 3, 4, 9}
        for i, j in product(range(len(seeds)), repeat=2):
            v0 = all_quotients - (minus_pronic[i] | plus_one_pronic[j])
            v2 = all_quotients - (plus_pronic[i] | minus_pronic[j])
            actual = points(residual([(1, seeds[i]), (3, seeds[j])]))
            assert actual == {4 * z for z in v0} | {4 * z + 2 for z in v2} == set()
            assert residual([(0, seeds[i]), (2, seeds[j])]) == 0
        print("I_64: 16 fully reoptimized single-row completions, 32 compatible double-row certificates")
    else:
        assert root == 3 and length == 9 and len(seeds) == 5
        assert {label for label in range(modulus) if any(
            row[label] == global_capacity for row in table
        )} == {2, 6}
        print("I_81: 45 reoptimized completions, full rows on an exact host occur only at labels 2 and 6")
    print(f"{len(table) * len(label_pairs)} boundary-loss inequalities")


if __name__ == "__main__":
    verify_case(2, 16, 7, 16)
    verify_case(3, 9, 4, 21)
