"""Exact degree-three SOS and moment checks for distant square-difference blocks."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb, isqrt, prod


def independent(points):
    return all(isqrt(y - x) ** 2 != y - x for x, y in combinations(sorted(points), 2))


def selected(points, mask):
    return tuple(x for i, x in enumerate(points) if mask >> i & 1)


def check_local_certificate():
    # In the Boolean stable-set quotient, X_a X_b reduces to X_(a union b)
    # if the union is independent, and vanishes otherwise.
    points = tuple(range(7))
    valid = {s for s in range(1 << len(points)) if independent(selected(points, s))}
    assert max(s.bit_count() for s in valid) == 3
    total = Counter()
    for support in valid:
        atom = {s: (-1) ** (s.bit_count() - support.bit_count())
                for s in valid if (s & support) == support}
        assert all(s.bit_count() <= 3 for s in atom)
        square = Counter()
        for s, coefficient in atom.items():
            for t, other in atom.items():
                if (s | t) in valid:
                    square[s | t] += coefficient * other
        slack = 3 - support.bit_count()
        for s, coefficient in square.items():
            total[s] += slack * coefficient
    target = {1 << i: -1 for i in points}
    target[0] = 3
    assert {s: c for s, c in total.items() if c} == target
    print(f"degree-3 local SOS checked on {len(valid)} independent monomials")


def check_sharp_pair_bounds():
    points = tuple(range(8))
    patterns = [selected(points, s) for s in range(256) if independent(selected(points, s))]
    assert max(map(len, patterns)) == 4
    full = [(0, 2, 5, 7)]
    assert [p for p in patterns if len(p) == 4] == full
    for gap, expected in [(81, 7), (72, 8)]:
        distances = range(gap - 7, gap + 8)
        squares = {z for z in distances if isqrt(z) ** 2 == z}
        assert squares == ({gap} if gap == 81 else set())
        joint_max = max(len(a) + len(b)
                        for a in patterns for b in patterns
                        if independent(a + tuple(gap + x for x in b)))
        assert joint_max == expected
        print(f"gap={gap}: sharp pair capacity={joint_max}")
    return full[0]


def check_equal_matrices(pattern):
    gap = 72
    support = pattern + tuple(gap + x for x in pattern)
    assert independent(support)
    # The first site is always occupied. The other seven sites carry the bits.
    # For each row monomial, store the indicators of the 64 outcomes as a bitset.
    rows = [s for s in range(256) if s.bit_count() <= 3]
    grams = []
    for parity in (0, 1):
        states = [(bits << 1) | 1 for bits in range(128) if bits.bit_count() % 2 == parity]
        row_values = [sum(1 << j for j, a in enumerate(states) if (s & a) == s) for s in rows]
        grams.append(tuple((a & b).bit_count() for a in row_values for b in row_values))
        marginals = [Fraction(sum((a & window) == window for a in states), len(states))
                     for window in (15, 240)]
        joint = Fraction(states.count(255), len(states))
        assert marginals == [Fraction(1, 8), Fraction(1, 16)]
        assert joint == (Fraction(1, 64) if parity else 0)
        print(f"parity={parity}: full-block marginals={marginals[0]},{marginals[1]}; joint={joint}")
    # All other rows of the ambient M3 contain an always-unoccupied site.
    assert grams[0] == grams[1]
    print(f"both M3 matrices coincide on all {len(rows)} x {len(rows)} support-row entries")


def check_near_capacity_couplings(size, threshold):
    # A block can carry any independent support of the stated size. The check
    # concerns the deletion laws; the symbolic argument applies to size=D(U).
    k = size // 6
    assert 0 < threshold < k
    signed = {0: Fraction(1), threshold: -prod(Fraction(j*k, j*k - threshold) for j in range(1, 7))}
    for j in range(1, 7):
        signed[j*k] = Fraction((-1)**(j-1) * comb(6, j) * threshold, j*k - threshold)
    for degree in range(7):
        assert sum(weight * loss**degree for loss, weight in signed.items()) == 0
    mass = sum(weight for weight in signed.values() if weight > 0)
    laws = [{loss: sign * weight / mass for loss, weight in signed.items() if sign * weight > 0}
            for sign in (1, -1)]
    moments = []
    near = []
    for law in laws:
        assert sum(law.values()) == 1
        moments.append([sum(weight * Fraction(comb(size - loss, s), comb(size, s))
                            for loss, weight in law.items()) for s in range(7)])
        near.append(sum(weight for loss, weight in law.items() if loss < threshold))
    assert moments[0] == moments[1]
    assert near == [1 / mass, 0]
    mean_loss = sum(loss * weight for loss, weight in laws[0].items())
    assert mean_loss <= Fraction(32 * threshold * k, k - threshold)
    # Correlate the signs across the two blocks, or anticorrelate them.
    for s in range(7):
        for t in range(7 - s):
            same = (moments[0][s] * moments[0][t] + moments[1][s] * moments[1][t]) / 2
            opposite = (moments[0][s] * moments[1][t] + moments[1][s] * moments[0][t]) / 2
            assert same == opposite
    joint_same = (near[0]**2 + near[1]**2) / 2
    joint_opposite = near[0] * near[1]
    assert joint_same > 0 and joint_opposite == 0
    print(f"size={size}, losses<{threshold}: joint={float(joint_same):.6f} vs 0"
          f"; equal moments checked exactly")

    # Even and odd hidden signs have identical one- and two-block marginals.
    # Given the signs, delete independently in the three blocks.
    sign_classes = [[signs for signs in product((0, 1), repeat=3) if sum(signs) % 2 == parity]
                    for parity in (0, 1)]
    for degrees in product(range(7), repeat=3):
        if sum(degrees) <= 6:
            triple_moments = [sum(prod(moments[sign][s] for sign, s in zip(signs, degrees))
                                  for signs in group) / len(group)
                              for group in sign_classes]
            assert triple_moments[0] == triple_moments[1]
    joint = [sum(prod(near[sign] for sign in signs) for signs in group) / len(group)
             for group in sign_classes]
    assert joint == [near[0]**3 / 4, 0]
    print(f"three-block near-capacity probabilities={float(joint[0]):.6f} vs 0"
          f"; all mixed moments through degree 6 verified")


if __name__ == "__main__":
    check_local_certificate()
    check_equal_matrices(check_sharp_pair_bounds())
    check_near_capacity_couplings(60000, 2)
