"""Certify small Paley factors and two real integer row layouts."""

from functools import cache
from itertools import combinations, permutations, product
from math import isqrt, log


def paley(p):
    squares = {x * x % p for x in range(1, p)}

    def edge(x, y):
        return (y - x) % p in squares

    return edge


def certificate_sizes(p):
    edge = paley(p)

    @cache
    def decomposable(vertices):
        if len(vertices) < 3:
            return True
        whole = frozenset(vertices)
        modules = set()
        for size in range(1, len(vertices)):
            for a in map(frozenset, combinations(vertices, size)):
                if all(len({edge(x, y) for x in a}) == 1 for y in whole - a):
                    modules.add(a)
        for a in modules:
            b = whole - a
            if b in modules and all(decomposable(tuple(sorted(group))) for group in (a, b)):
                return True
        for a, b in combinations(modules, 2):
            if a & b:
                continue
            c = whole - a - b
            if c not in modules:
                continue
            x, y, z = map(min, (a, b, c))
            if edge(x, y) == edge(y, z) == edge(z, x):
                if all(decomposable(tuple(sorted(group))) for group in (a, b, c)):
                    return True
        return False

    def transitive(vertices):
        return all(edge(x, y) != edge(y, z) or edge(y, z) != edge(z, x)
                   for x, y, z in combinations(vertices, 3))

    def largest(predicate):
        total = 0
        layer = [()]
        while layer:
            maximum = layer[0]
            following = []
            for subset in layer:
                for vertex in range(subset[-1] + 1 if subset else 0, p):
                    extended = subset + (vertex,)
                    if predicate(extended):
                        following.append(extended)
                    total += 1
            layer = following
        return maximum, total

    kappa, cuts = largest(decomposable)
    trans, transitive_checks = largest(transitive)
    return kappa, trans, cuts + transitive_checks


def check_integer_rows(kappa, trans):
    edge3, edge7 = paley(3), paley(7)

    def lex_edge(x, y):
        return next(edge3(u, v) for u, v in zip(x, y) if u != v)

    for depth in (2, 3):
        low_words = tuple(product(range(3), repeat=depth))
        match = next((images for images in permutations(low_words, len(kappa))
                      if all(lex_edge(images[i], images[j]) != edge7(kappa[i], kappa[j])
                             for i, j in combinations(range(len(kappa)), 2))), None)
        if match is not None:
            break
    assert match is not None
    left_period, right_period = 3 ** (2 * depth), 7 ** 2
    modulus = left_period * right_period

    def residue(x, y):
        a = sum(digit * 9 ** i for i, digit in enumerate(x))
        return a + left_period * ((y - a) * pow(left_period, -1, right_period) % right_period)

    seed = (0, 2, 5, 8)
    concurrent = {residue(x, y) + modulus * z
                  for x, y in zip(match, kappa) for z in seed}
    seq = sorted(trans, key=lambda x: sum(edge7(x, y) for y in trans if y != x))
    serial = {residue(match[0], y) + modulus * (9 * i + z)
              for i, y in enumerate(seq) for z in seed}
    assert len(concurrent) == 4 * len(kappa)
    assert len(serial) == 4 * len(trans)
    checked = 0
    for host in (concurrent, serial):
        for left, right in combinations(sorted(host), 2):
            gap = right - left
            assert isqrt(gap) ** 2 != gap
            checked += 1
    return checked


if __name__ == "__main__":
    model_checks = 0
    for q, expected in ((7, (4, 3)), (11, (5, 4)), (19, (7, 5))):
        kappa, trans, tested = certificate_sizes(q)
        model_checks += tested
        assert (len(kappa), len(trans)) == expected
        coefficient = len(kappa) ** 2 * len(trans)
        assert coefficient < q ** 2
        rate = max(2 / 3, (log(coefficient) + log(q)) / (log(coefficient) + 2 * log(q)))
        print(f"(3,{q}): kappa={len(kappa)}, T={len(trans)}, critical index <= {rate:.12f}")
        if q == 7:
            integer_checks = check_integer_rows(kappa, trans)
    print(f"{model_checks} finite tournament candidate checks and {integer_checks} exact integer gap checks.")
