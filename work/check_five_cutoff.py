"""Independent exact checks of C_5(25n,h)=10 C_5(n,h), using no row decomposition."""

from functools import lru_cache
from math import isqrt


def forbidden(d, h):
    if isqrt(d) ** 2 == d:
        return True
    while d % 25 == 0:
        d //= 25
    return d >= h and d % 5 in (1, 4)


def bits(mask):
    while mask:
        b = mask & -mask
        yield b.bit_length() - 1
        mask -= b


def capacity(n, h):
    rows = [sum(1 << j for j in range(n) if j != i and forbidden(abs(i-j), h))
            for i in range(n)]

    @lru_cache(maxsize=200000)
    def solve(mask):
        if mask == 0:
            return 0
        # First split disconnected components of the actual conflict graph.
        unseen = mask
        front = mask & -mask
        while front:
            unseen ^= front
            found = 0
            for i in bits(front):
                found |= rows[i]
            front = found & unseen
        if unseen:
            return solve(mask ^ unseen) + solve(unseen)
        # Branch on inclusion or exclusion of a highest-degree vertex.
        i = max(bits(mask), key=lambda j: (rows[j] & mask).bit_count())
        rest = mask ^ (1 << i)
        return max(1 + solve(rest & ~rows[i]), solve(rest))

    answer = solve((1 << n) - 1)
    solve.cache_clear()
    return answer


if __name__ == "__main__":
    assert forbidden(6, 6) and not forbidden(6, 7)
    assert forbidden(150, 6) and not forbidden(150, 7)
    assert forbidden(25, 1000)
    witness = [1, 3, 6, 8, 11, 14, 16, 21, 35, 38, 40, 43, 45, 48]
    assert len(set(witness)) == 14 and 1 <= min(witness) <= max(witness) <= 50
    assert all(isqrt(y-x) ** 2 != y-x for x in witness for y in witness if y > x)
    assert capacity(50, 50) == len(witness)
    assert capacity(50, 2) == 10
    print("D(50) = 14, C5(50,2) = 10")
    for n in range(1, 9):
        answers = []
        for h in range(1, n + 1):
            expected = 10 * capacity(n, h)
            got = capacity(25 * n, h)
            assert got == expected, (n, h, got, expected)
            answers.append(got)
        print(n, answers, flush=True)
