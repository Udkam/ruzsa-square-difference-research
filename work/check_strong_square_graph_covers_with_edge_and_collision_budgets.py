"""Check the exact five-point strong-product chart and weighted kernel identities."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import isqrt


VERTICES = tuple(product(range(5), repeat=2))


def strong_adjacent(x, y):
    return x != y and all((a - b) % 5 in (0, 1, 4) for a, b in zip(x, y))


def square_edge(a, b):
    difference = abs(a - b)
    return difference > 0 and isqrt(difference) ** 2 == difference


ADJACENCY = {x: {y for y in VERTICES if strong_adjacent(x, y)} for x in VERTICES}


def admits_cycle_homomorphism(domain):
    def search(available):
        if not available:
            return True
        vertex = min(available, key=lambda x: (available[x].bit_count(),
                                                -len(ADJACENCY[x] & available.keys())))
        for color in range(5):
            if not available[vertex] & (1 << color):
                continue
            allowed = (1 << ((color + 1) % 5)) | (1 << ((color - 1) % 5))
            reduced = {x: (mask & allowed if x in ADJACENCY[vertex] else mask)
                       for x, mask in available.items() if x != vertex}
            if all(reduced.values()) and search(reduced):
                return True
        return False

    first = min(domain)
    return search({x: 1 if x == first else 31 for x in domain})


def check_exact_cover():
    assert all((b - a) % 5 in (1, 4) for a in range(25) for b in range(25) if square_edge(a, b))
    permitted = [[b for b in range(32)
                  if all(sum((mask >> i) & 1 for mask in (a, b) for i in (j, (j + 1) % 5)) <= 2
                         for j in range(5))] for a in range(32)]
    counts = Counter()
    for a in range(32):
        for b in permitted[a]:
            for c in permitted[b]:
                for d in permitted[c]:
                    count_first = sum(row.bit_count() for row in (a, b, c, d))
                    if count_first + 5 < 11:
                        continue
                    for e in permitted[d]:
                        count = count_first + e.bit_count()
                        if count < 11 or a not in permitted[e]:
                            continue
                        domain = {x for x in VERTICES if (a, b, c, d, e)[x[0]] >> x[1] & 1}
                        assert not admits_cycle_homomorphism(domain)
                        counts[count] += 1
    assert counts == {11: 1250, 12: 25}

    witness = {x for x in VERTICES if x[0] in (0, 2)}
    assert len(witness) == 10
    assert all(square_edge(x[1], y[1]) for x in witness for y in ADJACENCY[x] & witness)
    coverage = Counter(((x[0] + i) % 5, (x[1] + j) % 5)
                       for i, j in VERTICES for x in witness)
    assert all(coverage[x] == 10 for x in VERTICES)
    print("C5 strong square to G25: max domain 10, exact fractional cover cost 5/2.")
    print("Checked all 1250 triangle-free 11-point domains and all 25 12-point domains.")
    return witness


def kernel(x, y):
    entry = (Fraction(5, 2), Fraction(5, 4), 0, 0, Fraction(5, 4))
    return entry[(x[0] - y[0]) % 5] * entry[(x[1] - y[1]) % 5]


def check_kernel(witness):
    gamma = Fraction(1, 3)
    diagonal = Fraction(25, 4)
    colors = (0, 1, 0, 1, 2)
    charts = (
        (witness, lambda x: x[1]),
        (VERTICES, lambda x: (x[0] + 2 * x[1]) % 5),
        (VERTICES, lambda x: (x[0] + x[1]) % 2),
    )
    for universe, f in charts:
        push = Counter()
        for x, y in product(universe, repeat=2):
            push[f(x), f(y)] += kernel(x, y)
        trace_product = sum(value for (i, j), value in push.items() if colors[i % 5] == colors[j % 5])
        lost_weight = sum(abs(kernel(x, y)) for x, y in product(universe, repeat=2)
                          if f(x) != f(y) and not square_edge(f(x), f(y)))
        collision = sum(n * n for n in Counter(f(x) for x in universe).values())
        assert gamma * len(universe) ** 2 <= gamma * sum(push.values()) <= trace_product
        assert trace_product <= diagonal * collision + lost_weight
    print("Kernel budget verified for an exact chart, omitted square edges, and colliding images.")


if __name__ == "__main__":
    check_kernel(check_exact_cover())
