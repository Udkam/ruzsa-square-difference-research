"""Integer norm identities and adaptive squareclass-menu wedge counts."""

from collections import Counter, defaultdict
from itertools import combinations, product
from math import gcd, isqrt
from random import Random

from check_first_square_capacity_increment import clique_search


def square_class(n):
    return next(n // (r * r) for r in range(isqrt(n), 0, -1) if n % (r * r) == 0)


def multiply_classes(a, b):
    return a * b // gcd(a, b) ** 2


def divisor_count(n):
    return sum(2 - (r * r == n) for r in range(1, isqrt(n) + 1) if n % r == 0)


def check_norms(width):
    tables = {}
    identities = 0
    for x, z in combinations(range(width), 2):
        d = z - x
        counts = Counter()
        for y in range(width):
            if y in (x, z):
                continue
            n = y - x
            value = n * (n - d)
            sign = 1 if value > 0 else -1
            core = multiply_classes(square_class(abs(n)), square_class(abs(n - d)))
            root = isqrt(abs(value) // core)
            assert core * root**2 == abs(value)
            assert (2 * n - d) ** 2 - sign * core * (2 * root) ** 2 == d**2
            counts[core] += 1
            identities += 1
        tables[x, z] = counts
        assert max(counts.values()) <= 16 * divisor_count(d**2) * width.bit_length()
    return tables, identities


def check_menu(points, menus, tables, core):
    groups = defaultdict(list)
    calibrated = 0
    for x, z in combinations(points, 2):
        witness = next(((u, v) for u, v in product(menus[x], menus[z])
                        if multiply_classes(u, v) == core[z - x]), None)
        if witness is None:
            continue
        left, right = witness
        groups[x, left].append(z)
        groups[z, right].append(x)
        calibrated += 1

    membership = sum(map(len, menus.values()))
    wedge_counts = Counter()
    for attached in groups.values():
        wedge_counts.update(combinations(sorted(attached), 2))
    wedges = sum(wedge_counts.values())
    assert 4 * calibrated**2 <= membership * (2 * wedges + 2 * calibrated)

    for (x, z), count in wedge_counts.items():
        products = {multiply_classes(u, v) for u, v in product(menus[x], menus[z])}
        assert count <= sum(tables[x, z][value] for value in products)
    products_total = 0
    for x, z in combinations(points, 2):
        products_total += len({multiply_classes(u, v) for u, v in product(menus[x], menus[z])})
    maximum_codegree = max(max(table.values()) for table in tables.values())
    assert wedges <= maximum_codegree * products_total
    return calibrated, wedges


def main():
    width = 64
    tables, identities = check_norms(width)
    a, b = 1, 0
    pell = 0
    while True:
        a, b = a + 2 * b, a + b
        y = 3 * (a * a + 2 * b * b + 1) // 2
        if y >= 10**12:
            break
        gap_product = y * (y - 3)
        assert 2 * isqrt(gap_product // 2) ** 2 == gap_product
        assert all(isqrt(gap)**2 != gap for gap in (3, y, y - 3))
        pell += 1

    _, cliques, extendable = clique_search(width)
    rng = Random(6419)
    classes = [n for n in range(1, 26) if square_class(n) == n]
    subgroup = [n for n in range(1, 31) if 30 % n == 0]
    core = [0] + [square_class(n) for n in range(1, width)]
    cases = edges = wedges = 0
    capacity = 0
    for n in range(1, width + 1):
        capacity += extendable((1 << n) - 1, capacity + 1)
        if n not in (16, 23, 30, 38, 48, 58, 64):
            continue
        mask = next(cliques((1 << n) - 1, capacity))
        points = [x for x in range(n) if mask >> x & 1]
        for pool in (classes, subgroup):
            for _ in range(30):
                menus = {x: sorted(rng.sample(pool, rng.randint(1, len(pool)))) for x in points}
                edge_total, wedge_total = check_menu(points, menus, tables, core)
                edges += edge_total
                wedges += wedge_total
                cases += 1
    print(f'{identities} signed Pell-norm identities and {pell} actual witness triples.')
    print(f'{cases} menus on exact hosts, {edges} calibrated pairs, {wedges} same-label wedges.')


if __name__ == '__main__':
    main()
