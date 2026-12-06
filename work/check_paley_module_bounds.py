"""Independent source checks for the Paley triangle and consecutive replacement bounds."""
from functools import lru_cache
from itertools import combinations
from collections import Counter


def vertices(mask):
    while mask:
        first = mask & -mask
        yield first.bit_length() - 1
        mask ^= first


def squares(p):
    return {v * v % p for v in range(p)}


def direct_optimum(p):
    residue = squares(p)
    n = 3 * p
    outgoing = [sum(1 << j for j in range(n) if i != j
                    and (j % p - i % p) % p in residue
                    and (j // p - i // p) % 3 in {0, 1}) for i in range(n)]

    @lru_cache(None)
    def optimum(mask):
        return max((1 + optimum(mask & ~(1 << x) & ~outgoing[x])
                    for x in vertices(mask)), default=0)
    return optimum((1 << n) - 1)


def cyclic_triangle(triple, outgoing):
    return all(sum(outgoing[x] >> y & 1 for y in triple) == 1 for x in triple)


def check_exterior(size):
    p = 47
    residue = squares(p) - {0}
    outgoing = [sum(1 << y for y in range(p) if (y-x) % p in residue)
                for x in range(p)]
    full = (1 << p) - 1
    counts = Counter()
    checked = 0

    def inspect(chain, available):
        nonlocal checked
        if len(chain) < size:
            for x in vertices(available):
                inspect(chain + (x,), available & outgoing[x])
            return
        for cut in range(size + 1):
            candidates = full
            for x in chain[:cut]:
                candidates &= outgoing[x]
            for x in chain[cut:]:
                candidates &= ~(outgoing[x] | (1 << x))
            inner = tuple(vertices(candidates))
            counts[len(inner)] += 1
            if len(inner) <= 7 - size:
                continue
            triples = [set(triple) for triple in combinations(inner, 3)
                       if cyclic_triangle(triple, outgoing)]
            if len(inner) == 8 - size:
                assert triples
            elif len(inner) == 9 - size:
                assert any(a.isdisjoint(b) for a, b in combinations(triples, 2))
            else:
                raise AssertionError((chain, inner))
            checked += 1

    inspect((0, 1), outgoing[0] & outgoing[1])
    print(f"{size} exterior rows: {dict(sorted(counts.items()))}, "
          f"{checked} require one or two cycle covers")


def verify_large_witness():
    p = 47
    word = (23, 136, 108, 104, 67, 134, 61, 6, 36, 127, 102, 100, 66, 58, 49)
    residue = squares(p)
    assert len(set(word)) == 15
    assert all((y % p - x % p) % p not in residue
               or (y // p - x // p) % 3 not in {0, 1}
               for x, y in combinations(word, 2))


if __name__ == "__main__":
    verify_large_witness()
    for p, expected in ((3, 4), (7, 6), (11, 8)):
        assert direct_optimum(p) == expected
    check_exterior(3)
    check_exterior(4)
