"""Check CRT root orbits, their farthest first root, and grouped rational approximations."""

from collections import defaultdict
from fractions import Fraction
from functools import cache
from itertools import product
from math import isqrt, prod


def prime_factors_if_squarefree(t: int) -> list[int]:
    factors = []
    remaining = t
    for p in range(2, isqrt(t) + 1):
        if remaining % p == 0:
            factors.append(p)
            remaining //= p
            if remaining % p == 0:
                return []
    if remaining > 1:
        factors.append(remaining)
    return factors


def root_sets(t: int) -> dict[int, set[int]]:
    actual = defaultdict(set)
    for r in range(t):
        actual[r * r % t].add(r)
    return actual


def predicted(t: int, factors: list[int], delta: int) -> dict[int, set[int]]:
    weights = [t // p for p in factors]
    # The inequality in the theorem is strict at both ends of the root interval.
    ranges = [range((delta - 1) // e + 1) for e in weights]
    answer = {}
    for counts in product(*ranges):
        widths = [c * e for c, e in zip(counts, weights)]
        width = sum(widths)
        if width >= delta or sum(counts) % 2 == 0:
            continue
        roots = {(t - width) // 2}
        for step in widths:
            roots |= {r + step for r in roots}
        square = min(roots) ** 2 % t
        assert square not in answer, (t, delta, counts)
        answer[square] = roots
        for p, e, c in zip(factors, weights, counts):
            assert (4 * square - (e * c) ** 2) % p == 0
    return answer


def compare(t: int, factors: list[int], h: int, actual: dict[int, set[int]]) -> int:
    missing = {d: roots for d, roots in actual.items() if d and min(roots) > h}
    assert missing == predicted(t, factors, t - 2 * h), (t, h)
    return len(missing)


def check_farthest_first_root(t: int, factors: list[int], actual: dict[int, set[int]]) -> None:
    # Zero is omitted: for squarefree t its first strictly positive root would be t.
    farthest = (t - t // max(factors)) // 2
    assert max(min(roots) for d, roots in actual.items() if d) == farthest
    assert actual[farthest ** 2 % t] == {farthest, t - farthest}


@cache
def dirichlet(c: int, p: int, bound: int) -> tuple[int, int]:
    """Return the first denominator attaining |qc/p-a| <= 1/bound, by integer tests."""
    for q in range(1, min(bound, p) + 1):
        a = (2 * q * c + p) // (2 * p)
        if abs(q * c - a * p) * bound <= p:
            return q, a
    raise AssertionError((c, p, bound))


def check_grouped_steps(
    t: int, factors: list[int], h: int, d: int, root: int,
) -> tuple[dict[tuple[int, int, int], int], list[tuple[int, ...]]]:
    """Check both fixed-numerator blocks and zero-sum blocks with varying numerators."""
    assert 1 <= h and 2 * h < t and root ** 2 % t == d and d != 0
    bound = (2 * t + h - 1) // h
    groups = defaultdict(list)
    start = 0
    for p in factors:
        e = t // p
        residue = 2 * root * pow(e, -1, p) % p
        c = min(residue, p - residue)
        if c == 0:
            continue
        q, a = dirichlet(c, p, bound)
        difference = q * c - a * p
        sign = 1 if difference >= 0 else -1
        groups[q, sign].append((a, c * e, Fraction(abs(difference), q * p)))
        # Starting at -sign*c*e/2 in this coordinate makes a flip add sign*c*e.
        start += (-sign * c * pow(2, -1, p) % p) * e

    start %= t
    assert start ** 2 % t == d and h < start < t - h

    def advance(current: int, q: int, sign: int, block: list) -> int:
        numerator = sum(a for a, _, _ in block)
        assert 0 < len(block) <= q and numerator % q == 0
        step = sign * (sum(weight for _, weight, _ in block) - numerator // q * t)
        assert step == t * sum(error for _, _, error in block)
        assert 0 <= step and step * bound <= t
        # Do not reduce modulo t: the forbidden arc prevents wrapping.
        current += step
        assert current ** 2 % t == d and h < current < t - h
        return current

    fixed_current = zero_sum_current = start
    total_tail = Fraction(0)
    total_error = Fraction(0)
    block_counts = {}
    mixed_blocks = []
    for (q, sign), values in groups.items():
        by_numerator = defaultdict(list)
        for value in values:
            by_numerator[value[0]].append(value)
        for a, same in by_numerator.items():
            blocks = len(same) // q
            block_counts[q, a, sign] = blocks
            for i in range(blocks):
                fixed_current = advance(fixed_current, q, sign, same[q * i:q * (i + 1)])
            assert sum(error for _, _, error in same[q * blocks:]) < Fraction(1, bound)

        total_error += sum(error for _, _, error in values)
        remaining = values.copy()
        while len(remaining) >= q:
            prefix_positions = {0: 0}
            residue = 0
            for stop, (a, _, _) in enumerate(remaining[:q], 1):
                residue = (residue + a) % q
                if residue in prefix_positions:
                    first = prefix_positions[residue]
                    block = remaining[first:stop]
                    del remaining[first:stop]
                    zero_sum_current = advance(zero_sum_current, q, sign, block)
                    numerators = tuple(a for a, _, _ in block)
                    if len(set(numerators)) > 1:
                        mixed_blocks.append(numerators)
                    break
                prefix_positions[residue] = stop
            else:
                raise AssertionError("No equal prefix residues among q+1 prefixes.")
        tail = sum(error for _, _, error in remaining)
        assert tail <= Fraction(q - 1, q * bound)
        total_tail += tail
    assert 0 <= fixed_current - start < t - 2 * h
    assert 0 <= zero_sum_current - start < t - 2 * h
    assert total_error == Fraction(zero_sum_current - start, t) + total_tail
    assert total_tail < 2 and total_error < 3
    return block_counts, mixed_blocks


def prescribed_orbit(factors: list[int], coefficients: list[int]) -> tuple[int, int, set[int]]:
    """Compute the complete sign orbit for chosen local coefficient magnitudes."""
    t = prod(factors)
    roots = {0}
    for p, c in zip(factors, coefficients, strict=True):
        assert 0 < 2 * c < p
        weight = (c * pow(2, -1, p) % p) * (t // p)
        roots = {(old + sign * weight) % t for old in roots for sign in (-1, 1)}
    d = next(iter(roots)) ** 2 % t
    assert len(roots) == 2 ** len(factors) and all(r * r % t == d for r in roots)
    return t, d, roots


def check_nontrivial_blocks() -> dict[tuple[int, int, int], int]:
    # Five values near 1/2, four above 1/3, three below 1/3 and two near zero.
    half = [211, 223, 227, 229, 233]
    third_above = [239, 241, 251, 257]
    third_below = [263, 269, 271]
    near_zero = [277, 281]
    factors = half + third_above + third_below + near_zero
    coefficients = ([p // 2 for p in half] + [(p + 2) // 3 for p in third_above]
                    + [p // 3 for p in third_below] + [1] * len(near_zero))
    t, d, roots = prescribed_orbit(factors, coefficients)
    h = t // 24
    assert min(roots) > h
    blocks, _ = check_grouped_steps(t, factors, h, d, min(roots))
    assert blocks == {(2, 1, -1): 2, (3, 1, 1): 1, (3, 1, -1): 1, (1, 0, 1): 2}
    return blocks


def check_mixed_numerators() -> tuple[int, ...]:
    # Neither numerator occurs five times. The first three give 1+2+2 = 0 (mod 5).
    factors = [401, 409, 419, 421, 431]
    numerators = [1, 2, 2, 1, 2]
    coefficients = [(a * p + 4) // 5 for a, p in zip(numerators, factors)]
    t, d, roots = prescribed_orbit(factors, coefficients)
    h = t // 20
    assert min(roots) > h
    fixed, mixed = check_grouped_steps(t, factors, h, d, min(roots))
    assert fixed == {(5, 1, 1): 0, (5, 2, 1): 0} and mixed == [(1, 2, 2)]
    return mixed[0]


def main() -> None:
    cases = 0
    rational_cases = 0
    for t in range(3, 352, 2):
        factors = prime_factors_if_squarefree(t)
        if not factors:
            continue
        actual = root_sets(t)
        check_farthest_first_root(t, factors, actual)
        for h in range(t // 4 + 1, (t + 1) // 2):
            compare(t, factors, h, actual)
            cases += 1
        cutoffs = {1, 2, t // 8, (t + 3) // 4, t // 2}
        for h in sorted(h for h in cutoffs if 1 <= h and 2 * h < t):
            for d, roots in actual.items():
                if d and min(roots) > h:
                    check_grouped_steps(t, factors, h, d, min(roots))
                    rational_cases += 1
    example = 101 * 103
    count = compare(example, [101, 103], 4951, root_sets(example))
    assert count == 6
    # With a tiny cutoff, the sum of the ungrouped coordinate widths can exceed one.
    factors = [3, 5, 7]
    coefficients = [1, 2, 3]
    t, d, roots = prescribed_orbit(factors, coefficients)
    assert min(roots) > 1 and sum(Fraction(c, p) for c, p in zip(coefficients, factors)) > 1
    check_grouped_steps(t, factors, 1, d, min(roots))
    blocks = check_nontrivial_blocks()
    mixed = check_mixed_numerators()
    print(f"Verified complete root sets for {cases} modulus/cutoff pairs.")
    print("Verified the farthest first root for every odd squarefree modulus from 3 to 351.")
    print(f"Example t={example}, H=4951: {count} missed squares.")
    print(f"Verified rational blocks for {rational_cases} missed-square/cutoff pairs.")
    print(f"Small-cutoff example: t={t}, H=1, d={d}, first root {min(roots)}.")
    print(f"Constructed 14-prime orbit: complete blocks by (q,a,sign) = {blocks}.")
    print(f"Constructed 5-prime orbit: a mixed zero-sum block modulo 5 has numerators {mixed}.")


if __name__ == "__main__":
    main()
