"""Integer checks for three-window root gaps and the Pell boundary examples."""

from collections import Counter
from functools import lru_cache
from itertools import islice, product
from math import isqrt

from check_antipodal_short_square_matchings import divisor_count
from check_first_square_capacity_increment import clique_search
from check_record_middle_digit_roots import capacities_from_ends, points, square_edges


@lru_cache(maxsize=None)
def exterior_pair_neighbors(a, b):
    gap = b - a
    result = []
    for small_factor in range(1, isqrt(gap) + 1):
        if gap % small_factor:
            continue
        large_factor = gap // small_factor
        if large_factor <= small_factor or (large_factor - small_factor) % 2:
            continue
        smaller = (large_factor - small_factor) // 2
        larger = (large_factor + small_factor) // 2
        result.extend((a - smaller * smaller, a + larger * larger))
    return tuple(result)


def is_square_distance(x, y):
    gap = abs(x - y)
    return gap > 0 and isqrt(gap) ** 2 == gap


def remote_triples(first, second, third, padding):
    if not (first and second and third):
        return set()
    first_left, last_right = min(first), max(third)
    triples = set()
    for a, b in product(first, second):
        for y in exterior_pair_neighbors(a, b):
            if first_left - padding < y < last_right + padding:
                continue
            for c in third:
                if is_square_distance(y, c):
                    triples.add((a, b, c, y))
    return triples


def check_determinant(triples):
    both = Counter()
    for a, b, c, y in triples:
        root0, root1, root2 = (isqrt(abs(y - x)) for x in (a, b, c))
        first, second = abs(root1 - root0), abs(root2 - root1)
        side = 1 if y > c else -1
        assert second * (b - a) - first * (c - b) == side * first * second * (first + second)
        both[side] += 1
    return both


def check_generic_layouts():
    checks = Counter()
    for distance, width in ((9, 1), (13, 2), (21, 3), (35, 4), (53, 5), (89, 5)):
        first = tuple(range(width))
        second = tuple(range(distance, distance + width))
        for padding in (distance, distance * width, 4 * distance * width, distance * distance):
            bad = 0
            for gap in range(distance, 2 * distance + 1):
                third = tuple(range(distance + gap, distance + gap + width))
                triples = remote_triples(first, second, third, padding)
                sides = check_determinant(triples)
                checks.update(layouts=1, left=sides[-1], right=sides[1])
                bad += bool(triples)
            assert bad * padding <= 160 * width * distance * distance
            checks["bad_layouts"] += bad
    return checks


def check_exact_hosts(capacities, cliques):
    checks = Counter()
    for width in (35, 48, 58, 73, 92):
        for mask in islice(cliques((1 << width) - 1, capacities[width]), 4):
            host = points(mask)
            for distance, block in ((9, 2), (13, 3), (17, 4)):
                if 3 * distance + block > width:
                    continue
                for origin in (0, min(6, width - 3 * distance - block)):
                    first = [a for a in host if origin <= a < origin + block]
                    second = [b for b in host if origin + distance <= b < origin + distance + block]
                    assert max(len(first), len(second)) <= capacities[block]
                    for padding in (distance, 2 * distance):
                        remote = 0
                        full = 0
                        for gap in range(distance, 2 * distance + 1):
                            third = [c for c in host if origin + distance + gap <= c < origin + distance + gap + block]
                            triples = remote_triples(first, second, third, padding)
                            check_determinant(triples)
                            remote += len({y for _, _, _, y in triples})
                            full += len(triples)
                        tau = max(divisor_count(t) for t in range(1, 2 * distance + 1))
                        bound = 8 * block * len(first) * len(second) * tau * (1 + distance // isqrt(padding))
                        assert remote <= full <= bound
                        checks.update(menus=1, exact_remote=remote, exact_triples=full)
                    for gap in range(distance, 2 * distance + 1):
                        third = [c for c in host if origin + distance + gap <= c < origin + distance + gap + block]
                        if remote_triples(first, second, third, distance):
                            continue
                        assert distance >= (block - 1) ** 2 // 4
                        coalition = set(first + second + third)
                        local_left = max(0, origin - distance)
                        local_right = min(width, origin + 2 * distance + gap + block)
                        trapped = []
                        for y in range(width):
                            if y in host:
                                continue
                            blockers = {a for a in host if is_square_distance(y, a)}
                            if len(blockers) >= 3 and blockers <= coalition:
                                trapped.append(y)
                        assert all(local_left <= y < local_right for y in trapped)
                        local_width = local_right - local_left
                        assert len(trapped) * capacities[local_width] <= (2 * local_width - 1) * len(coalition)
                        checks.update(capacity_checks=1, captured=len(trapped))
    return checks


def check_pell_examples():
    count = wide_count = 0
    k, j = 1, 0
    for power in range(1, 22):
        k, j = 3 * k + 4 * j, 2 * k + 3 * j
        assert k * k - 2 * j * j == 1
        if power < 3 or power % 2 == 0:
            continue
        assert j % 4 == 2
        scalar = k ** 3 + 2 * j ** 3
        radical = k * k * j + k * j * j
        floor_center = (scalar + isqrt(2 * radical * radical)) // 2
        for raw in (floor_center, j ** 4):
            center = raw - (raw - 2) % 4
            distance = 2 * center * j + j * j
            gap = 2 * center * k - k * k
            old = (0, distance, distance + gap)
            assert not square_edges(old)
            y = (center + j) ** 2
            assert all(is_square_distance(y, a) for a in old)
            padding = y - old[-1]
            expected_gap = isqrt(2 * distance * distance)
            width = gap - expected_gap + 1
            if raw == floor_center:
                assert abs(gap - expected_gap) <= 1
                assert 4 * padding * padding >= distance ** 3
                count += 1
            else:
                assert width > 0 and width * width >= distance
                assert distance * width <= 5 * padding <= 10 * distance * width
                wide_count += 1
    return count, wide_count


def check_four_drift():
    cases = 0
    for center in (30, 60, 100, 300):
        for j, k in product(range(1, 6), repeat=2):
            added = 2 * j
            for right in (False, True):
                sign = 1 if right else -1
                gap1 = 2 * center * j + sign * j * j
                gap3 = 2 * (center - sign * k) * added - sign * added * added
                assert abs(gap3 - 2 * gap1) == 4 * j * k + 6 * j * j
                cases += 1
    return cases


def check_captured_leaf(capacity):
    host = (0, 2, 5, 7, 10, 12)
    coalition = {2, 7, 12}
    assert len(host) == capacity[13] and not square_edges(host)
    captured = []
    for y in range(13):
        blockers = {a for a in host if is_square_distance(y, a)}
        if y not in host and len(blockers) >= 3 and blockers <= coalition:
            captured.append(y)
    assert 3 in captured
    assert not remote_triples((2,), (7,), (12,), 5)
    assert len(captured) * capacity[13] <= 25 * len(coalition)
    return captured


if __name__ == "__main__":
    adjacency, cliques, extendable = clique_search(97)
    capacities = capacities_from_ends(97, adjacency, extendable)
    layouts = check_generic_layouts()
    hosts = check_exact_hosts(capacities, cliques)
    assert layouts["left"] and layouts["right"] and hosts["exact_remote"]
    print("All integer block layouts", dict(layouts))
    print("Unchanged exact extremizer layout menus", dict(hosts))
    print("Separate sharp Pell scales d^(3/2) and dU", check_pell_examples())
    print("Four-window quadratic drift identities", check_four_drift())
    print("I13 genuine captured leaves with three blockers", check_captured_leaf(capacities))
