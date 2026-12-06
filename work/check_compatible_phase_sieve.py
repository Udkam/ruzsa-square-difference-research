"""Check simultaneous modular replacements against actual integer square graphs."""
from functools import lru_cache
from itertools import combinations, product
from math import prod

from check_wide_exchange_paths import maximum_independent


@lru_cache(None)
def capacity(n):
    return maximum_independent(range(n))


@lru_cache(None)
def full_capacity(n, p, c):
    return sum(capacity(len(range(t, n, p * p))) for t in range(c, p * p, p))


def verify_replacements():
    checks = 0
    best_single = -100
    special = None
    p = 13
    residues = {r * r % p for r in range(p)}
    families = [group for k in (1, 2, 3) for group in combinations(range(p), k)
                if all((x - y) % p not in residues for x, y in combinations(group, 2))]
    for L in range(4, 18):
        for A in maximum_independent(range(L), True):
            for W in (L + 1, L + 4, L + 8):
                for group in families:
                    removed = {a for a in A if any((a - c) % p in residues for c in group)}
                    reservoir = tuple(x for x in range(W) if x % p in group)
                    added = sum(full_capacity(W, p, c) for c in group)
                    assert maximum_independent(reservoir) == added
                    assert maximum_independent(set(A) - removed | set(reservoir)) == len(A) - len(removed) + added
                    assert len(A) - len(removed) + added <= capacity(W)
                    if L == 14 and W == 22:
                        if len(group) == 1:
                            best_single = max(best_single, added - len(removed))
                        if A == (0, 3, 5, 8, 10, 13) and group == (2, 8):
                            special = (added - len(removed), tuple(sorted(set(A) - removed | set(reservoir))))
                    checks += 1
    assert best_single == 0 and special == (1, (0, 2, 8, 10, 13, 15, 21))
    assert sum(1 for _ in maximum_independent(range(14), True)) == 7
    print(checks, "compatible-family capacities and protected unions; seven-old-extrema example", special)


def verify_product_support():
    # Rational values multiplying the normalized local test by (p+1) keep all sums exact.
    pset = (5, 13, 17)
    groups = ((5,), (13,), (17,), (5, 13), (5, 17), (13, 17))
    full = prod(pset)
    test = []
    for d in groups:
        values = []
        for x in range(full):
            factor = 1
            for p in d:
                c = sum(d) % p
                sq = {r * r % p for r in range(p)}
                factor *= (1 - p) if (x - c) % p in sq else (p + 1)
            values.append(factor)
        assert sum(values) == 0
        test.append(values)
    checked = 0
    nonzero = 0
    for indices in product(range(len(groups)), repeat=4):
        counts = {p: sum(p in groups[i] for i in indices) for p in pset}
        value = sum(prod(test[i][x] for i in indices) for x in range(full))
        if 1 in counts.values():
            assert value == 0
            checked += 1
        elif value:
            nonzero += 1
    print(checked, "zero fourth-moment terms with a private prime;", nonzero, "nonzero other terms")


if __name__ == "__main__":
    verify_replacements()
    verify_product_support()
