"""Exact ranked-pair counts for all extremizers in [0,73).

Run with python -B research/ranked_extremizer_pairs.py.
Each witness triple is (left endpoint, right endpoint, square period).
"""

from collections import Counter
from functools import cache
from itertools import combinations
from math import gcd, isqrt, prod

from square_block_experiment import extremizers

Pair = tuple[int, int, int]


@cache
def squares(modulus: int) -> set[int]:
    return {r * r % modulus for r in range(modulus)}


def compatible(first: Pair, second: Pair) -> bool:
    x, y, q = first
    u, v, p = second
    g = gcd(q, p)
    if len({x, y, u, v}) < 4 or (u - x) % g == 0:
        return False
    square = squares(g)
    return ((u - x) % g not in square or v < x) and (
        (x - u) % g not in square or y < u
    )


def largest_family(candidates: list[Pair]) -> tuple[Pair, ...]:
    # A clique is exactly a family passing every cross-pair requirement.
    following = [0] * len(candidates)
    for i, j in combinations(range(len(candidates)), 2):
        left, right = candidates[i], candidates[j]
        linked = compatible(left, right)
        # Independent check using actual endpoint ordering, including overlap.
        g = gcd(left[2], right[2])
        direct = all((abs(x - y) % g) not in squares(g)
                     for x in left[:2] for y in right[:2])
        assert linked == direct
        if linked:
            following[i] |= 1 << j

    best = ()
    chosen = []

    def visit(available: int) -> None:
        nonlocal best
        if len(chosen) > len(best):
            best = tuple(chosen)
        while len(chosen) + available.bit_count() > len(best):
            bit = available & -available
            available ^= bit
            i = bit.bit_length() - 1
            chosen.append(candidates[i])
            visit(available & following[i])
            chosen.pop()

    visit((1 << len(candidates)) - 1)
    return best


def main() -> None:
    templates = sorted(extremizers(73))
    assert len(templates) == 12 and all(len(a) == 20 for a in templates)
    digits = {5 * j + a for j in range(5) for a in (0, 2)}
    assert set(templates[3]) == digits | {50 + x for x in digits}
    passing = {}
    for modulus in (4, 9, 16, 25):
        passing[modulus] = []
        for index, template in enumerate(templates, 1):
            counts = Counter(point % modulus for point in template)
            lengths = {residue: 1 + (72 - residue) // modulus for residue in counts}
            lhs = 20**80 * prod(lengths[r] ** (3 * count) for r, count in counts.items())
            rhs = 73**60 * prod(count ** (4 * count) for count in counts.values())
            if lhs <= rhs:
                passing[modulus].append(index)
    assert passing == {4: [], 9: [], 16: [], 25: [2, 3, 4, 8, 10]}
    normalized = {}
    for point in templates[3]:
        quotient, remainder = divmod(point, 25)
        normalized.setdefault(remainder, set()).add(quotient)
    assert len(normalized) == 10 and all(site == {0, 2} for site in normalized.values())
    print("Square cuts meeting the 3/4 entropy threshold:", passing)
    distribution = Counter()
    other_periods = set()
    for index, template in enumerate(templates, 1):
        pairs = [(x, y, r * r) for x, y in combinations(template, 2)
                 for r in range(2, isqrt(y - x) + 1) if (y - x) % (r * r) == 0]
        other_periods.update(pair for pair in pairs if pair[2] != 25)
        variable = largest_family(pairs)
        fixed_candidates = {}
        for x, y, q in pairs:
            if y - x == 2 * q:
                fixed_candidates.setdefault(q, []).append((x, y, q))
        common = max(map(largest_family, fixed_candidates.values()), key=len, default=())
        assert len(variable) == len(common) == sum(x + 50 in template for x in template)
        distribution[len(variable), len(common)] += 1
        print(f"{index:2d}  variable={len(variable)} {variable}  common={len(common)} {common}")
        print(f"    A={template}")
    print("Joint distribution (variable, common):", sorted(distribution.items()))
    other = largest_family(sorted(other_periods))
    assert len(other) == 4 and len(other_periods) == 90
    print("Pooled non-25 candidates by period:", sorted(Counter(q for _, _, q in other_periods).items()))
    print("Pooled non-25 maximum:", len(other), other)


if __name__ == "__main__":
    main()
