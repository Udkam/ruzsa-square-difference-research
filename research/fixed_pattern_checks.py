"""Finite checks for extension of square-difference-free sets. Uses only Python."""

from math import isqrt


def square_graph(n: int) -> list[int]:
    squares = {r * r for r in range(1, isqrt(n - 1) + 1)}
    return [
        sum(1 << y for y in range(n) if abs(x - y) in squares)
        for x in range(n)
    ]


def check_extensions(n: int) -> tuple[int, int]:
    neighbours = square_graph(n)
    independent = [False] * (1 << n)
    independent[0] = True
    for mask in range(1, 1 << n):
        bit = mask & -mask
        rest = mask - bit
        independent[mask] = independent[rest] and not (rest & neighbours[bit.bit_length() - 1])

    def extremizer(length: int) -> int:
        return max((s for s in range(1 << length) if independent[s]), key=int.bit_count)

    guard_cases = 0
    for modulus in (3, 4, 5, 7):
        if modulus >= n:
            continue
        short = extremizer(n - modulus)
        bad = {sign * r * r % modulus for r in range(modulus) for sign in (-1, 1)}
        for residue in range(modulus):
            fibre = sum(1 << x for x in range(residue, n, modulus))
            safe = sum(1 << x for x in range(n) if (x - residue) % modulus not in bad)
            phases = [(short << h) & safe for h in range(modulus)]
            assert sum(v.bit_count() for v in phases) == (modulus - len(bad)) * short.bit_count()
            best = max(phases, key=int.bit_count)
            seed = fibre
            while True:
                if independent[seed]:
                    result = seed | best
                    assert independent[result] and result & fibre == seed
                    guard_cases += 1
                if seed == 0:
                    break
                seed = (seed - 1) & fibre

    shift_cases = 0
    shifts = isqrt(n)
    short = extremizer(n - shifts)
    for seed, admissible in enumerate(independent):
        if not admissible:
            continue
        forbidden = 0
        bits = seed
        while bits:
            bit = bits & -bits
            forbidden |= neighbours[bit.bit_length() - 1]
            bits -= bit
        phases = [short << h for h in range(shifts)]
        base = max((v & ~forbidden for v in phases), key=int.bit_count)
        result = seed | base
        assert independent[result] and result & seed == seed
        assert shifts * (short.bit_count() - base.bit_count()) <= sum(
            (v & forbidden).bit_count() for v in phases
        )
        shift_cases += 1
    return shift_cases, guard_cases


def check_columns(p: int, n: int) -> int:
    """Check the square roots, column independence, and lengths at both ends."""
    cases = 0
    column_step = p * p
    root_for = {r * r % p: r for r in range(1, (p + 1) // 2)}
    for y in range(n):
        depth = min(y, n - 1 - y)
        if y % p == 0 or depth < 4 * column_step:
            continue
        sign = -1 if y % p in root_for else 1
        first = root_for[-sign * y % p]
        columns = set()
        for root in range(first, isqrt(depth // 4) + 1, p):
            z = y + sign * root * root
            assert 0 <= z < n and z % p == 0
            col = z // p % p
            assert col not in columns
            columns.add(col)
            offset = col * p
            t = (z - offset) // column_step
            last = (n - 1 - offset) // column_step
            physical = min(z, n - 1 - z) / column_step
            assert abs(min(t, last - t) - physical) < 1
            cases += 1
    return cases


if __name__ == "__main__":
    counts = [check_extensions(n) for n in range(5, 18)]
    print("Fixed-position seeds:", sum(pair[0] for pair in counts))
    print("Single-residue seeds:", sum(pair[1] for pair in counts))
    cases = sum(
        check_columns(p, n)
        for p in (11, 19, 23, 31, 43)
        for n in (p**3, p**3 + p**2 // 3 + 1)
    )
    print("Square neighbours in distinct columns:", cases)
