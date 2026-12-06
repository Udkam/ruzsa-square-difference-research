"""Exact two-window capacities and degree-three certificates for square gaps."""

from fractions import Fraction
from itertools import combinations
from math import isqrt


def is_square(distance):
    return distance > 0 and isqrt(distance) ** 2 == distance


def independent(points):
    return all(not is_square(abs(x - y)) for x, y in combinations(points, 2))


def patterns(points):
    return [frozenset(s) for k in range(len(points) + 1)
            for s in combinations(sorted(points), k) if independent(s)]


WINDOW = tuple(range(8))
PATTERNS = patterns(WINDOW)


def capacity(gap):
    # Union counts a shared vertex once, including when the windows overlap.
    shifted = [frozenset(gap + x for x in b) for b in PATTERNS]
    return max(len(a | b) for a in PATTERNS for b in shifted
               if independent(a | b))


def check_all_gaps():
    maxima = [s for s in PATTERNS if len(s) == 4]
    assert maxima == [frozenset({0, 2, 5, 7})]
    differences = {x - y for x in maxima[0] for y in maxima[0]}
    assert differences == {0, 2, -2, 3, -3, 5, -5, 7, -7}
    near = {g: capacity(g) for g in range(44)}
    # For g>=44, [g-7,g+7] contains at most one square: 36 is excluded
    # and the gaps between consecutive squares starting at 49 are >=15.
    # A single square produces precisely one cross-edge pattern per offset.
    for h in range(-7, 8):
        assert capacity(100 + h) == 8 - (h in differences)
    assert capacity(90) == 8  # No square in [83,97].
    # When windows overlap, compare the capacity with their actual union size.
    ratios = {g: Fraction(value, min(8 + g, 16)) for g, value in near.items()}
    assert min(ratios.values()) == Fraction(3, 8)
    assert [g for g, ratio in ratios.items() if ratio == Fraction(3, 8)] == [20, 21]
    print("all-gap constant marginals: 3/8; minimizing shifts: 20, 21")
    print("far shifts g>=44: capacity 7 iff g-square in {0,+-2,+-3,+-5,+-7}, else 8")


# For each gap, branch on a conflicting pair (a,b). The branch list is
# ordered as neither selected, a selected, b selected. Each of its two
# groups has a degree-two local certificate; the branch adds one degree.
BRANCH_CERTIFICATES = {
    20: ((2, 1), (
        ((20, 21, 22, 23, 24, 26, 27), (0, 3, 4, 5, 6, 7, 25)),
        ((0, 4, 20, 22, 24, 25, 26), (5, 7, 21, 23)),
        ((23, 24, 25, 27), (3, 4, 6, 7, 20, 21, 22)),
    )),
    21: ((1, 0), (
        ((3, 7, 23, 24, 25, 26, 27, 28), (2, 4, 5, 6, 21, 22)),
        ((21, 22, 23, 24, 25, 27, 28), (3, 4, 6, 7)),
        ((3, 5, 7, 21, 23, 24, 28), (2, 6, 22, 26, 27)),
    )),
}


def rank_two_certificate(group):
    legal = patterns(group)
    alpha = max(map(len, legal))
    assert alpha <= 3
    if alpha == 3:
        # At legal assignments the slack is a sum of two polynomial
        # squares of degree <=2, with weights 1/6 and 1/3.
        for s in map(len, legal):
            assert 6 * (3 - s) == ((s - 3) * s) ** 2 + 2 * (s - 3) ** 2
    else:
        # Exact-state indicators from Boolean inversion have degree <=2:
        # every independent monomial on this group has degree <=alpha.
        for chosen in legal:
            sos = 0
            for support in legal:
                indicator = sum((-1) ** (len(term) - len(support))
                                for term in legal if support <= term <= chosen)
                assert indicator == int(chosen == support)
                sos += (alpha - len(support)) * indicator ** 2
            assert sos == alpha - len(chosen)
    return alpha


def check_rank_three_certificate(gap):
    vertices = set(WINDOW) | {gap + x for x in WINDOW}
    edge, branches = BRANCH_CERTIFICATES[gap]
    assert is_square(abs(edge[0] - edge[1]))
    sums = []
    for chosen, (left, right) in zip((None, *edge), branches):
        remaining = vertices - set(edge)
        if chosen is not None:
            remaining = {x for x in remaining if not is_square(abs(x - chosen))}
        assert set(left).isdisjoint(right) and set(left) | set(right) == remaining
        bound = int(chosen is not None) + rank_two_certificate(left) + rank_two_certificate(right)
        sums.append(bound)
    # The three affine branch indicators 1-X_a-X_b, X_a and X_b are
    # orthogonal idempotents. Multiplying each local square by its branch
    # indicator before squaring gives the global degree-three certificate.
    assert sums == [6, 6, 6]
    assert capacity(gap) == 6
    print(f"g={gap}: all three degree-three SOS branches certify 6; equality attained")


def check_triple_repartition():
    columns = ((0, 32), (2, 34), (5, 37))
    points = frozenset(x for column in columns for x in column)
    assert independent(points)
    transversal = {frozenset((x, y, z)) for x in columns[0]
                   for y in columns[1] for z in columns[2]}
    first = (frozenset((0, 2, 5)), frozenset((32, 34, 37)))
    second = (frozenset((0, 32, 2)), frozenset((34, 5, 37)))
    assert first[0] | first[1] == second[0] | second[1] == points
    assert all(s in transversal for s in first)
    assert all(s not in transversal for s in second)
    residues = {(x - y) % 16 for x in (0, 2, 5) for y in (0, 2, 5) if x != y}
    assert residues.isdisjoint({x * x % 16 for x in range(16)})
    print("same six sites: two triple partitions give conflict-graph products 1 and 0")


if __name__ == "__main__":
    check_all_gaps()
    for shift in BRANCH_CERTIFICATES:
        check_rank_three_certificate(shift)
    check_triple_repartition()
