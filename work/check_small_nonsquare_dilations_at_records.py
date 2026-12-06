"""Check finite strict-record losses and squareclass matchings in affine dilations."""

from collections import Counter
from functools import cache
from itertools import combinations
from math import isqrt

from check_first_square_capacity_increment import clique_search
from check_ordered_variable_period_renewal import squarefree_kernel
from check_record_middle_digit_roots import capacities_from_ends, points


def retained_size(host, kernels, classes):
    adjacent = [sum(1 << j for j, y in enumerate(host) if kernels[abs(x-y)] in classes)
                for x in host]

    @cache
    def independent(mask):
        if not mask:
            return 0
        i = max((j for j in range(len(host)) if mask >> j & 1),
                key=lambda j: (mask & adjacent[j]).bit_count())
        rest = mask ^ (1 << i)
        if not (mask & adjacent[i]):
            return 1 + independent(rest)
        return max(independent(rest), 1 + independent(rest & ~adjacent[i]))

    return independent((1 << len(host)) - 1)


def check_record():
    n = 102
    adjacency, cliques, extendable = clique_search(n)
    capacities = capacities_from_ends(n, adjacency, extendable)
    d = capacities[n]
    assert d == 25
    assert all(d**5 * u**3 > capacities[u]**5 * n**3 for u in range(1, n))
    hosts = [points(mask) for mask in cliques((1 << n) - 1, d)]
    assert len(hosts) == 20
    kernels = [0] + [squarefree_kernel(x) for x in range(1, n)]
    menus = ((2, 3), (2, 3, 5, 6, 7), (2, 3, 5, 6, 7, 10, 11, 13, 14, 15))
    counts = [Counter() for _ in menus]
    for host in hosts:
        sizes = {sf: retained_size(host, kernels, {sf}) for sf in menus[-1]}
        for menu, outcomes in zip(menus, counts, strict=True):
            adaptive_loss = d - max(sizes[sf] for sf in menu)
            common_size = retained_size(host, kernels, set(menu))
            outcomes[adaptive_loss, common_size] += 1
    assert counts == [
        {(10, 10): 4, (11, 10): 6, (11, 9): 4, (12, 9): 6},
        {(5, 6): 8, (6, 6): 12},
        {(1, 4): 4, (1, 5): 8, (2, 5): 8},
    ]

    joint_small, joint_all = {1, *menus[1]}, {1, *menus[2]}
    assert all(kernels[x] in joint_small for x in range(1, 10)) and kernels[20] in joint_small
    assert all(kernels[x] in joint_all for x in range(1, 17))
    for keep, mask in ((tuple(range(2, 102, 11)), joint_small), (tuple(range(16, 102, 17)), joint_all)):
        assert all(kernels[y-x] not in mask for x, y in combinations(keep, 2))
    print("I102: D=25, strict record at 3/5, 20 exact hosts")
    print("All hosts: the five classes <=7 jointly retain six; adaptive least loss is five or six.")
    print("The unrestricted joint optimum for those five classes plus squares is ten.")


def low_cube(menu):
    low, data, root_scale = [0], [], 1
    for d in menu:
        prime = next(p for p in range(2, d+1) if d % p == 0)
        increment = d * root_scale**2
        data.append((prime, increment))
        low += [x + increment for x in low]
        root_scale *= prime
    modulus = (root_scale * (max(menu) + 1))**2
    assert len(set(low)) == 2**len(menu) and max(low) < modulus
    return low, data, modulus


def check_cube(menu):
    digits, data, modulus = low_cube(menu)
    for i, j in combinations(range(len(digits)), 2):
        first_bit = (i ^ j) & -(i ^ j)
        prime, _ = data[first_bit.bit_length() - 1]
        gap, valuation = abs(digits[i] - digits[j]), 0
        while gap % prime == 0:
            gap //= prime
            valuation += 1
        assert valuation % 2 == 1 and modulus % prime**(valuation + 1) == 0

    host = (0, 2, 5, 7)
    graft = [x + modulus * y for x in digits for y in host]
    augmented = sorted(c + 900 * x for c in (0, 2, 5) for x in graft)
    for points_to_check in (sorted(graft), augmented):
        assert all(isqrt(y - x)**2 != y - x for x, y in combinations(points_to_check, 2))
    for d, (_, increment) in zip(menu, data, strict=True):
        assert isqrt(d * increment)**2 == d * increment
    assert {squarefree_kernel(y-x) for x, y in combinations((0, 2, 5), 2)} == {2, 3, 5}


if __name__ == "__main__":
    check_record()
    check_cube((2, 3, 5, 6, 7))
    check_cube((2, 3, 5, 6, 7, 10, 11))
    print("Cube matching and triangle checks passed for two squareclass menus")
