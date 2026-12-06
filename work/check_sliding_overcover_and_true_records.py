"""Check the all-start occupancy envelope and incompatible true-record windows."""

from collections import Counter
from heapq import heappop, heappush
from random import Random

from check_first_square_capacity_increment import clique_search
from check_record_middle_digit_roots import capacities_from_ends, points, square_edges


def cover_cost(n, widths):
    stop = n + max(widths)
    values = [0]
    for s in range(1, stop):
        values.append(min(values[s-w] + cost for w, cost in widths.items() if w <= s))
    return values[n], min(values[n:])


def prefix_profile(n, widths):
    distance = [0] + [n+1] * n
    agenda = [(0, 0)]
    while agenda:
        value, x = heappop(agenda)
        if value != distance[x]:
            continue
        steps = [(x+w, cost) for w, cost in widths.items() if x+w <= n]
        if x:
            steps.append((x-1, 0))
        for y, cost in steps:
            if value + cost < distance[y]:
                distance[y] = value + cost
                heappush(agenda, (distance[y], y))
    return distance


def obeys(bounds, prefix):
    n = len(prefix) - 1
    return all(prefix[i+w]-prefix[i] <= cap for w, cap in bounds.items() for i in range(n-w+1))


def check_projection():
    rng = Random(312097)
    for _ in range(48):
        n = rng.randrange(2, 11)
        widths = {1: 1}
        widths.update({w: rng.randrange(w+1) for w in range(2, n+1) if rng.randrange(2)})
        prefix = prefix_profile(n, widths)
        assert all(y-x in (0, 1) for x, y in zip(prefix, prefix[1:]))
        assert obeys(widths, prefix)
        actual = 0
        for mask in range(1 << n):
            if mask.bit_count() <= actual:
                continue
            literal_prefix = [(mask & ((1 << i)-1)).bit_count() for i in range(n+1)]
            if obeys(widths, literal_prefix):
                actual = mask.bit_count()
        assert actual == prefix[-1] == cover_cost(n, widths)[1]


def sliding_maximum(host, width, n):
    return max(sum(start <= x < start+width for x in host) for start in range(n-width+1))


def check_exact_records(capacities, cliques):
    for n, lower, upper, expected in (
        (97, 47, 85, {(13, 20): 8, (12, 20): 4, (12, 21): 1}),
        (102, 15, 95, {(5, 23): 12, (6, 22): 8}),
    ):
        assert all(capacities[n]**5*u**3 > capacities[u]**5*n**3 for u in range(1, n))
        hosts = [points(mask) for mask in cliques((1 << n)-1, capacities[n])]
        outcomes = Counter((sliding_maximum(host, lower, n), sliding_maximum(host, upper, n))
                           for host in hosts)
        assert outcomes == expected
        assert (capacities[lower], capacities[upper]) not in outcomes
        full_bounds = {w: capacities[w] for w in range(1, n+1)}
        assert obeys(full_bounds, capacities[:n+1])
        prefix_host = tuple(x for x in range(n) if capacities[x+1] > capacities[x])
        assert len(prefix_host) == capacities[n]
        assert [sliding_maximum(prefix_host, w, n) for w in (lower, upper)] == [
            capacities[lower], capacities[upper]
        ]
        print(f"I{n} all-position maxima at widths {lower},{upper}: {dict(sorted(outcomes.items()))}")


def check_local_legality(capacities):
    for n, support in (
        (26, (0, 3, 5, 8, 10, 13, 15, 18, 20, 23, 25)),
        (101, (0, 3, 6, 8, 13, 20, 27, 30, 32, 35, 37, 40, 47, 50, 58, 61,
               78, 80, 85, 88, 90, 93, 95, 98, 100)),
    ):
        assert capacities[n] == capacities[n-1] == len(support)-1
        assert square_edges(support) == {(0, n-1, 5 if n == 26 else 10)}
        bounds = {w: capacities[w] for w in range(1, n)}
        assert prefix_profile(n, bounds)[-1] == len(support)


if __name__ == "__main__":
    check_projection()
    adjacency, cliques, extendable = clique_search(102)
    capacities = capacities_from_ends(102, adjacency, extendable)
    mixed = {w: capacities[w] for w in (1, 13, 18)}
    profile = prefix_profile(97, mixed)
    assert obeys(mixed, profile) and profile[-1] == 44
    assert cover_cost(97, mixed) == (45, 44)
    assert cover_cost(97, {1: 1, 13: capacities[13]})[1] == 48
    assert cover_cost(97, {1: 1, 18: capacities[18]})[1] == 47
    assert capacities[97] == 24 and capacities[102] == 25
    check_exact_records(capacities, cliques)
    check_local_legality(capacities)
    print("At N=26 and 101, every proper window can be legal while one endpoint square adds one point.")
