"""Independent integer checks for periodic-square-template-converse.md."""

from functools import lru_cache
from itertools import combinations
from math import isqrt


def local_mask_max(adj):
    @lru_cache(None)
    def solve(mask):
        if not mask:
            return 0
        bit = mask & -mask
        i = bit.bit_length() - 1
        rest = mask ^ bit
        return max(solve(rest), 1 + solve(rest & ~adj[i]))
    return solve((1 << len(adj)) - 1)


def phys_oriented(p, r):
    period, length = p * r, p * p * r
    inv = pow(p, -1, r)
    actual = set()
    for x in range(0, length, p):
        label = (x // p) * inv % r
        for rt in range(1, isqrt(length - 1 - x) + 1):
            y = x + rt * rt
            if y % p == 0:
                actual.add((label, y // p * inv % r, rt // p))
    predicted = {
        (b, (b + v * v) % r, v)
        for b in range(r)
        for v in range(1, isqrt(r - 1) + 1)
        if (p * p * b % period) + p * p * v * v < length
    }
    assert actual == predicted
    return actual


def adjacency(r, ordered):
    adj = [0] * r
    for left, right, _ in ordered:
        adj[left] |= 1 << right
        adj[right] |= 1 << left
    return adj


def cyclic(r, max_root):
    return {(b, (b + v * v) % r, v) for b in range(r) for v in range(1, max_root + 1)}


def legal(values):
    ordered = sorted(values)
    return all(isqrt(y - x) ** 2 != y - x for x, y in combinations(ordered, 2))


def extremal_seed(r):
    for size in range(r, -1, -1):
        for subset in combinations(range(r), size):
            if legal(subset):
                return subset


def main():
    primes = (3, 5, 7, 11, 13, 17, 19, 23)
    cases = exact = extensions = 0
    for r in primes:
        for p in primes:
            if p == r:
                continue
            edges = phys_oriented(p, r)
            upper = cyclic(r, isqrt(r - 1))
            lower = cyclic(r, isqrt((p * r - r) // p))
            assert lower <= edges <= upper
            best = local_mask_max(adjacency(r, edges))
            assert (local_mask_max(adjacency(r, upper)) <= best
                    <= local_mask_max(adjacency(r, lower)))
            if p >= r:
                assert edges == upper
                assert best == local_mask_max(adjacency(r, upper))
                exact += 1
            cases += 1

            if r >= 7 and r % 4 == 3:
                base = [4 * a for a in extremal_seed(r // 4)]
                span = max(base) - min(base)
                residues = {p * p * b % (p * r) for b in base}
                bound = p * p * (3 * r - span)
                points = [x for x in range(0, bound, p) if x % (p * r) in residues]
                assert legal(points)
                assert sum(x < 2 * p * p * r for x in points) == 2 * p * len(base)
                extensions += 1

    assert (2, 0, 3) in cyclic(11, 3) - phys_oriented(3, 11)
    assert legal([x for x in range(99) if x % 33 in {0, 18}])
    assert len(extremal_seed(4)) == 2 and legal([0, 2])
    assert 10 % 95 == 10 and 1235 % 95 == 0 and 1235 < 3 * 25 * 19
    assert 1235 - 10 == 35 ** 2
    print(f"Checked {cases} prime pairs, including {exact} full ordinary-interval converses.")
    print(f"Checked {extensions} extensions past two full original blocks and a boundary counterexample.")


if __name__ == "__main__":
    main()
