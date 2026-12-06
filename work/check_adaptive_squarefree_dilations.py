"""Exact same-host dilation obstructions, squarefree menu counts, and Gauss phases."""

from cmath import exp, pi
from functools import cache
from itertools import combinations
from math import gcd, isqrt

from check_record_middle_digit_roots import capacities_from_ends, points
from check_first_square_capacity_increment import clique_search
from check_stable_thin_wing_square_cuts import exact_intervals


def graph_for_distances(host, distances):
    adjacency = [0] * len(host)
    for (i, x), (j, y) in combinations(enumerate(host), 2):
        if y - x in distances:
            adjacency[i] |= 1 << j
            adjacency[j] |= 1 << i
    return adjacency


def matching_and_cover(adjacency):
    full = (1 << len(adjacency)) - 1

    @cache
    def matching(state):
        if not state:
            return 0
        i = (state & -state).bit_length() - 1
        rest = state ^ (1 << i)
        return max([matching(rest)] + [1 + matching(rest ^ (1 << j))
                                       for j in range(len(adjacency)) if adjacency[i] & rest & (1 << j)])

    @cache
    def cover(state):
        for i, neighbors in enumerate(adjacency):
            candidates = neighbors & state
            if state & (1 << i) and candidates:
                j = (candidates & -candidates).bit_length() - 1
                return 1 + min(cover(state ^ (1 << i)), cover(state ^ (1 << j)))
        return 0

    return matching(full), cover(full)


def squarefree(value):
    return all(value % (d * d) for d in range(2, isqrt(value) + 1))


def exact_dilation_menu():
    width = 73
    graph, cliques, extendable = clique_search(width)
    capacities = capacities_from_ends(width, graph, extendable)
    assert capacities[width] == 20
    assert all(capacities[width] ** 5 * n ** 3 > capacities[n] ** 5 * width ** 3
               for n in range(1, width))
    hosts = [points(mask) for mask in cliques((1 << width) - 1, capacities[width])]
    assert len(hosts) == 12
    assert [d for d in range(2, 11) if squarefree(d) and d % 3 == 2] == [2, 5]
    covers = {2: set(), 5: set()}
    for host in hosts:
        assert matching_and_cover(graph_for_distances(host, {2, 18}))[0] == 10
        assert matching_and_cover(graph_for_distances(host, {5, 20}))[0] == 8
        assert matching_and_cover(graph_for_distances(host, {14, 56})) == (0, 0)
        for d in (2, 5):
            distances = {d * r * r for r in range(1, isqrt((width - 1) // d) + 1)}
            covers[d].add(matching_and_cover(graph_for_distances(host, distances))[1])
    assert covers == {2: {10, 11}, 5: {10, 11, 12}}
    return len(hosts), {d: sorted(covers[d]) for d in covers}


def check_short_class_averages():
    capacities, hosts = exact_intervals(48)
    cases = 0
    for width in range(15, len(hosts)):
        host = hosts[width]
        for base in range(2, 14):
            for horizon in (width // 2, width):
                count = sum((y - x) % d == 0 and isqrt((y - x) // d) ** 2 == (y - x) // d
                            for x, y in combinations(sorted(host), 2) if y - x <= horizon
                            for d in range(base, 2 * base + 1))
                assert count <= len(host) * capacities[base + 1] * isqrt(horizon // base)
                cases += 1
    return cases


def odd_gauss_signature(dilation, denominator):
    value = denominator
    signature = 1
    prime = 3
    while value % 2 == 0:
        value //= 2
    while prime * prime <= value:
        power = 0
        while value % prime == 0:
            value //= prime
            power += 1
        if power % 2:
            signature *= 1 if pow(dilation % prime, (prime - 1) // 2, prime) == 1 else -1
        prime += 2
    if value != 1:
        signature *= 1 if pow(dilation % value, (value - 1) // 2, value) == 1 else -1
    return signature


def check_gauss_cancellations():
    matched = canceled = vanished = 0
    for q in range(1, 91):
        phases = [exp(2j * pi * a / q) for a in range(q)]
        sums = [sum(phases[(a * r * r) % q] for r in range(q)) for a in range(q)]
        for a in range(q):
            if gcd(a, q) != 1:
                continue
            for d in (17, 33, 41, 57, 65, 73, 89):
                if gcd(d, q) != 1:
                    continue
                if q % 4 == 2:
                    assert abs(sums[a]) < 1e-9 and abs(sums[(d * a) % q]) < 1e-9
                    vanished += 1
                else:
                    factor = odd_gauss_signature(d, q)
                    assert abs(sums[(d * a) % q] - factor * sums[a]) < 1e-9
                    if factor == -1:
                        canceled += 1
                    else:
                        matched += 1
    return matched, canceled, vanished


if __name__ == "__main__":
    print("exact hosts and complete cover counts", exact_dilation_menu())
    print("short-window averaging tests", check_short_class_averages())
    print("Gauss phase retained, canceled, or vanish", check_gauss_cancellations())
