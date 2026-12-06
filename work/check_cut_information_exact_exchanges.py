"""Check strict left records and exact entropy comparisons for square exchanges."""

from collections import Counter
from math import isqrt, prod

from check_first_square_capacity_increment import clique_search
from check_stable_thin_wing_square_cuts import exact_intervals


def optimal_hosts(n, size):
    _, cliques, extendable = clique_search(n)
    full = (1 << n) - 1
    assert not extendable(full, size + 1)
    return {
        frozenset(x for x in range(n) if host >> x & 1)
        for host in cliques(full, size)
    }


def projection_counts(host, cuts):
    for cut in cuts:
        yield Counter(x % cut for x in host)
        yield Counter(x // cut for x in host)


def information_score(host, cuts):
    return prod(c ** c for counts in projection_counts(host, cuts) for c in counts.values())


def exchange_components(a, b):
    left, right = a - b, b - a
    adjacency = {x: set() for x in left | right}
    for x in left:
        for y in right:
            gap = abs(x - y)
            if isqrt(gap) ** 2 == gap:
                adjacency[x].add(y)
                adjacency[y].add(x)
    pending = left | right
    components = set()
    while pending:
        frontier = {next(iter(pending))}
        connected = set()
        while frontier:
            connected.update(frontier)
            frontier = {y for x in frontier for y in adjacency[x]} - connected
        assert len(connected & left) == len(connected & right)
        components.add(frozenset(connected))
        pending -= connected
    return components


def check_record(capacities, n, slope_numerator):
    return all(capacities[n] ** 3 * u ** slope_numerator
               > capacities[u] ** 3 * n ** slope_numerator for u in range(1, n))


def check_two_cut_record(capacities):
    a = frozenset((0, 3, 5, 8, 10, 13, 15, 18, 20))
    b = frozenset((0, 2, 5, 7, 10, 12, 15, 17, 20))
    assert capacities[21] == 9 and check_record(capacities, 21, 2)
    assert optimal_hosts(21, 9) == {a, b}
    assert exchange_components(a, b) == {a ^ b}
    assert {x - 1 for x in a - b} == b - a
    assert information_score(a, (4, 16)) == information_score(b, (4, 16)) == 364309069824
    assert 364309069824 < 9 ** 18


def check_coordinated_exchange(capacities):
    a = frozenset((0, 2, 5, 8, 10, 13, 15, 20, 32, 34, 37, 39, 42))
    b = frozenset((0, 3, 5, 8, 10, 22, 27, 29, 32, 34, 37, 40, 42))
    assert capacities[43] == 13 and check_record(capacities, 43, 1)
    hosts = optimal_hosts(43, 13)
    assert len(hosts) == 12 and {a, b} <= hosts
    score_a = information_score(a, (9,))
    score_b = information_score(b, (9,))
    assert score_a == 191102976 and 27 * score_b == 64 * score_a
    for host in hosts:
        if information_score(host, (9,)) > score_a:
            assert len(exchange_components(a, host)) >= 2
    components = exchange_components(a, b)
    assert components == {frozenset((2, 3, 15, 27, 39, 40)), frozenset((13, 20, 22, 29))}
    a_low, a_high = tuple(projection_counts(a, (9,)))
    b_low, b_high = tuple(projection_counts(b, (9,)))
    assert sorted(a_low.values()) == sorted(b_low.values())
    assert (a_high[1], a_high[3], b_high[1], b_high[3]) == (3, 2, 1, 4)
    for component in components:
        intermediate = (a - component) | (b & component)
        assert intermediate in hosts and information_score(intermediate, (9,)) == score_a
        _, high = tuple(projection_counts(intermediate, (9,)))
        assert (high[1], high[3]) == (2, 3)
        assert all(high[i] == a_high[i] for i in (0, 2, 4))


def check_strict_local_minimum(capacities):
    a = frozenset((0, 2, 5, 8, 10, 13, 15, 20, 23, 28, 50, 52, 55, 58, 60, 63, 65))
    b = (a - {20, 23, 28, 52}) | {43, 45, 48, 53}
    assert capacities[66] == 17 and check_record(capacities, 66, 1)
    hosts = optimal_hosts(66, 17)
    assert len(hosts) == 1060 and {a, b} <= hosts
    cuts = (4, 16)
    score_a = information_score(a, cuts)
    score_b = information_score(b, cuts)
    assert 1549681956 * score_b == 2573571875 * score_a
    assert exchange_components(a, b) == {frozenset((20, 45)),
                                         frozenset((23, 28, 43, 48, 52, 53))}
    tally = Counter()
    for host in hosts - {a}:
        score = information_score(host, cuts)
        comparison = (score > score_a) - (score < score_a)
        single_component = len(exchange_components(a, host)) == 1
        tally[single_component, comparison] += 1
    assert tally == {(True, -1): 189, (False, -1): 868, (False, 1): 2}


if __name__ == "__main__":
    capacities, _ = exact_intervals(66)
    check_two_cut_record(capacities)
    check_coordinated_exchange(capacities)
    check_strict_local_minimum(capacities)
    print("Three strict left records verified, with 2, 12, and 1060 exact optima respectively.")
    print("At N=43 the two exchanges are neutral separately and improve jointly by log(64/27)/13.")
    print("At N=66 all 189 single-component exchanges strictly worsen the two-cut objective.")
