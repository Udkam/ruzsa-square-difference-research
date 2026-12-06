"""Check exact canonical host obstructions, rooted updates and jump prices."""

from math import isqrt

from check_first_square_capacity_increment import clique_search
from check_record_middle_digit_roots import capacities_from_ends, points


def mask(coordinates):
    return sum(1 << x for x in coordinates)


def square_conflict(x, y):
    gap = abs(x - y)
    return gap > 0 and isqrt(gap) ** 2 == gap


def le_coordinates(left, right):
    return all(x <= y for x, y in zip(left, right))


def check_35(exact, capacities, exists):
    old = exact[35]
    canonical = (0, 2, 5, 7, 10, 12, 15, 17, 20, 22, 34)
    assert len(old) == 42 and canonical in old
    assert all(le_coordinates(canonical, host) for host in old)
    assert tuple(n for n in range(35) if capacities[n + 1] > capacities[n]) == canonical

    tail = (35, 36, 37)
    assert tuple(tuple(x for x in canonical if square_conflict(y, x)) for y in tail) == (
        (10, 34), (0, 20), (12,),
    )
    assert not exists(mask(canonical) | mask(tail), 12)
    assert capacities[38] == 12 and len(exact[38]) == 6
    assert all(tuple(x for x in result if x >= 35) == (37,) for result in exact[38])
    successful = [host for host in old if exists(mask(host) | mask(tail), 12)]
    assert len(successful) == 6 and min(map(sum, successful)) == 167
    witness = (0, 3, 5, 8, 10, 13, 15, 20, 27, 32, 34)
    assert witness in successful and witness + (37,) in exact[38]
    assert capacities[37] == 11 and square_conflict(37, 12)
    return len(old), len(successful), min(map(sum, successful)) - sum(canonical)


def check_56(exact, capacities, exists):
    old = exact[56]
    assert 20 ** 4 <= 56 ** 3 < 21 ** 4
    assert len(old) == 226 and (capacities[56], capacities[76]) == (15, 20)
    front = []
    for host in old:
        if not any(le_coordinates(other, host) for other in front):
            front.append(host)
    assert len(front) == 6
    tail = mask(range(56, 76))
    assert all(not exists(mask(host) | tail, 20) for host in front)
    assert any(exists(mask(host) | tail, 19) for host in front)
    successful = [host for host in old if exists(mask(host) | tail, 20)]
    assert successful == [(0, 3, 5, 8, 10, 13, 15, 18, 20, 23, 42, 47, 50, 53, 55)]
    witness = successful[0]
    prior = (0, 3, 5, 8, 10, 13, 15, 18, 20, 23, 37, 42, 47, 50, 55)
    assert prior in old and prior != witness and le_coordinates(prior, witness)
    final = tuple(sorted((set(witness) - {42, 47, 50}) | {58, 60, 63, 65, 68, 70, 73, 75}))
    assert final in exact[76]
    return len(old), len(front), len(successful)


def check_rooted_updates_and_prices(exact, capacities, weight):
    chosen = [min(table, key=lambda host: (sum(map(weight, host)), host)) for table in exact]
    prices = [sum(map(weight, host)) for host in chosen]
    debt = 0
    rooted_changes = 0
    for n in range(len(chosen) - 1):
        old = chosen[n]
        new = chosen[n + 1]
        if old != new:
            changed = set(old).symmetric_difference(new)
            assert n in changed
            reached = {n}
            todo = [n]
            for x in todo:
                for y in changed - reached:
                    if square_conflict(x, y):
                        reached.add(y)
                        todo.append(y)
            assert reached == changed
            rooted_changes += 1
        if capacities[n + 1] > capacities[n]:
            quiet = [sum(map(weight, host)) for host in exact[n]
                     if all(not square_conflict(n, x) for x in host)]
            jump_price = min(quiet) - prices[n]
            assert jump_price >= 0 and prices[n + 1] - prices[n] == weight(n) + jump_price
            debt += jump_price
        else:
            refund = prices[n] - prices[n + 1]
            assert refund >= 0
            debt -= refund
        area = sum((weight(t) - weight(t - 1))
                   * (capacities[t] - sum(x < t for x in new)) for t in range(1, n + 1))
        assert area == debt
    return rooted_changes, prices


if __name__ == "__main__":
    limit = 76
    adjacency, cliques, exists = clique_search(limit)
    capacities = capacities_from_ends(limit, adjacency, exists)
    exact = [tuple(sorted(tuple(points(value)) for value in cliques((1 << n) - 1, capacities[n])))
             for n in range(limit + 1)]
    print("Width 35: exact old hosts, gain-capable hosts, extra coordinate cost:",
          check_35(exact, capacities, exists))
    print("Width 56: exact old hosts, nondominated hosts, full-gain hosts:",
          check_56(exact, capacities, exists))
    linear = check_rooted_updates_and_prices(exact, capacities, lambda x: x)
    cutoff = check_rooted_updates_and_prices(exact, capacities, lambda x: int(x >= 22))
    assert tuple(linear[1][n] for n in (37, 38, 39, 40)) == (144, 204, 204, 183)
    print("Rooted canonical changes for linear and cutoff weights:", linear[0], cutoff[0])
