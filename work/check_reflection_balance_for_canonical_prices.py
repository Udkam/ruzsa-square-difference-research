"""Check reflected canonical support examples and signed Hall displacement."""

from itertools import combinations

from check_canonical_extremizers_and_jump_prices import mask, square_conflict
from check_first_square_capacity_increment import clique_search
from check_record_middle_digit_roots import capacities_from_ends, points


def reflect(host, width):
    return tuple(width - 1 - x for x in reversed(host))


def check_pooled_supports(cliques, exists):
    early35 = tuple(points(m) for m in cliques((1 << 35) - 1, 11))
    host35 = min(early35)
    right35 = reflect(host35, 35)
    union35 = set(host35) | set(right35) | {35, 36, 37}
    cover = ((17,), (22,), (0, 36), (2, 27), (5, 14), (7, 32), (12, 37),
             (20, 29), (15, 24), (34,), (10, 19, 35))
    assert len(cover) == 11 and set().union(*cover) == union35
    assert all(square_conflict(x, y) for clique in cover for x, y in combinations(clique, 2))
    assert exists(mask(union35), 11) and not exists(mask(union35), 12)

    early56 = tuple(points(m) for m in cliques((1 << 56) - 1, 15))
    assert 20 ** 4 <= 56 ** 3 < 21 ** 4 and len(early56) == 226
    plain = min(early56, key=sum)
    assert sum(host != plain and sum(host) <= sum(plain) for host in early56) == 0
    candidates = {}
    for penalty in (0, 10, 11):
        score = lambda host: sum(x + penalty * (x >= 53) for x in host)
        best = min(map(score, early56))
        candidates[penalty] = {host for host in early56 if score(host) == best}
    weighted = (0, 2, 5, 8, 10, 13, 15, 20, 32, 34, 37, 39, 42, 47, 52)
    assert candidates[0] == {plain} and candidates[10] == {plain, weighted}
    assert candidates[11] == {weighted}
    tail = set(range(56, 76))
    plain_pool = set(plain) | set(reflect(plain, 56)) | tail
    assert exists(mask(plain_pool), 19) and not exists(mask(plain_pool), 20)
    weighted_pool = set(weighted) | set(reflect(weighted, 56)) | tail
    witness = (0, 3, 5, 8, 10, 13, 15, 18, 20, 23, 53, 55, 58, 60, 63, 65, 68, 70, 73, 75)
    assert set(witness).issubset(weighted_pool)
    assert not any(square_conflict(x, y) for x, y in combinations(witness, 2))
    assert not exists((1 << 76) - 1, 21)
    return (len(union35), len(cover)), (len(early56), len(witness))


def recover_matching(left, right):
    paired = {}

    def augment(x, visited):
        for y in right:
            if y in visited or not square_conflict(x, y):
                continue
            visited.add(y)
            if y not in paired or augment(paired[y], visited):
                paired[y] = x
                return True
        return False

    for x in left:
        assert augment(x, set())
    return tuple((x, y) for y, x in paired.items())


def check_price_balance(cliques, capacities):
    count = 0
    global_examples = []
    for width in (27, 35, 56, 76):
        size = capacities[width]
        all_hosts = tuple(tuple(points(m)) for m in cliques((1 << width) - 1, size))
        for a, b in ((1, width - 1), (width // 3, width - width // 3),
                     (width // 2, width - width // 2)):
            cuts = tuple(range(a, b + 1))
            weight = lambda x: sum(t <= x for t in cuts)
            first = min(all_hosts, key=lambda host: (sum(map(weight, host)), host))
            last = reflect(first, width)
            assert last in all_hosts
            assert sum(map(weight, last)) == max(sum(map(weight, host)) for host in all_hosts)
            price = sum(capacities[t] - sum(x < t for x in first) for t in cuts)
            slack = sum(capacities[t] + capacities[width - t] - size for t in cuts)
            matched = recover_matching(tuple(sorted(set(first) - set(last))),
                                       tuple(sorted(set(last) - set(first))))
            displacement = sum(weight(y) - weight(x) for x, y in matched)
            assert slack == 2 * price + displacement
            if a == 1:
                global_examples.append((width, price, slack, displacement))
                if 4 * price < slack:
                    long = sum(4 * size * (y - x) >= slack for x, y in matched)
                    assert 4 * (width - 1) * long >= slack
            count += 1
    return count, global_examples


if __name__ == "__main__":
    adjacency, cliques, exists = clique_search(76)
    capacities = capacities_from_ends(76, adjacency, exists)
    print("Pooled support/certificate sizes and altered-weight example:", check_pooled_supports(cliques, exists))
    print("Exact reflected Hall balances and global examples (N, P, G, drift):",
          check_price_balance(cliques, capacities))
