"""Exact couplings on true square-window cycles (standard library only)."""

from fractions import Fraction
from itertools import combinations, permutations, product
from math import isqrt


def square(d):
    return d > 0 and isqrt(d) ** 2 == d


def maximum_sets(n):
    best, menus = 0, []

    def search(x, chosen):
        nonlocal best, menus
        if len(chosen) + n-x < best:
            return
        if x == n:
            if len(chosen) > best:
                best, menus = len(chosen), []
            menus.append(frozenset(chosen))
            return
        if not any(square(x-y) for y in chosen):
            search(x+1, chosen + (x,))
        search(x+1, chosen)

    search(0, ())
    return best, menus


def lift_cycle(centers, width):
    pairs = list(combinations(range(len(centers)), 2))
    cycle = {(i, i+1) for i in range(len(centers)-1)} | {(0, len(centers)-1)}
    assert {pair for pair in pairs if square(centers[pair[1]]-centers[pair[0]])} == cycle
    # For these small witnesses this is a finite search for a fully valid scale.
    for q in range(width, (6*width+2)*len(centers)**2*2):
        if all(square(q*q*(centers[j]-centers[i])+t) == ((i, j) in cycle and t == 0)
               for i, j in pairs for t in range(1-width, width)):
            return q, cycle
    raise AssertionError("No verified scale")


def check_cycle(centers, width, peak):
    q, edges = lift_cycle(centers, width)
    ell = len(centers)
    shifted = frozenset(x+1 for x in peak)
    assert not peak & shifted and max(shifted) < width
    menus = [peak, shifted]
    covers = {}
    for occupied in range(1 << ell):
        active = [(i, j) for i, j in edges if occupied >> i & occupied >> j & 1]
        covers[occupied] = min(
            mask.bit_count() for mask in range(1 << ell)
            if all(((mask >> i) | (mask >> j)) & 1 for i, j in active)
        )
    full = (1 << ell)-1
    costs = []
    for bits in range(1 << ell):
        windows = [menus[(bits >> i) & 1] for i in range(ell)]
        # The physical edge test in lift_cycle makes labels independent components.
        cost = sum(covers[sum((x in a) << i for i, a in enumerate(windows))]
                   for x in peak | shifted)
        costs.append(cost)
    assert min(costs) == len(peak)
    assert any(costs[b] == costs[full^b] == len(peak) for b in range(1 << ell))
    for missing in range(ell):
        assert any(all(((b >> i) ^ (b >> j)) & 1 for i, j in edges
                       if missing not in (i, j)) for b in range(1 << ell))
    print(f"C{ell}: q={q}, {len(costs)} tuples, exact joint cost={min(costs)}")


def main():
    width = 22
    m, menus = maximum_sets(width)
    assert (m, len(menus)) == (9, 4)
    assert all(not menus[i] & menus[j] for i, j in [(0, 2), (1, 3)])
    # A sufficiently distant pair of width-22 windows has at most one
    # offending offset. Each offset admits its own whole-menu permutation.
    for t in range(1-width, width):
        assert any(all(not any(x+t in menus[perm[i]] for x in a)
                       for i, a in enumerate(menus)) for perm in permutations(range(4)))
    q, _ = lift_cycle([0, 9, 25], width)
    def cost(t):
        return 3*m - len(set.union(set(), *(menus[i] for i in t)))
    tuples = list(product(range(4), repeat=3))
    cheap = [t for t in tuples if cost(t) <= 8]
    assert min(cost(t) for t in tuples) == 5
    assert set(cheap) == set(permutations((0, 1, 3))) | set(permutations((0, 2, 3)))
    assert all(cost(t) == 5 and sum(i in (1, 2) for i in t) == 1 for t in cheap)
    for j in range(3):
        marginal = [Fraction(sum(t[j] == i for t in cheap), len(cheap)) for i in range(4)]
        assert sum(abs(p-Fraction(1, 4)) for p in marginal)/2 == Fraction(1, 6)
    lower = sum(max(0, Fraction(3*sum(x in a for a in menus), 4)-1)
                for x in range(width))
    distinct = list(permutations(range(4), 3))
    assert lower == Fraction(sum(map(cost, distinct)), len(distinct)) == 7
    assert max(map(cost, distinct)) == 9
    print(f"All I22 extremizers: {len(menus)}, size={m}, q={q}, pair=0, triple=7")
    print("Verified perfect matchings for all 43 signed offsets on the entire menu")
    print("TV thresholds: 1 for R=0..4, 1/6 for R=5..8, 0 for R>=9")
    for centers in ([0, 9, 25], [0, 1, 2, 3, 4], [0, 1, 2, 3, 7, 8, 9],
                    [0, 1, 2, 3, 7, 8, 24, 40, 121]):
        check_cycle(centers, width, menus[0])

    colors = [frozenset((a, a+2, a+5)) for a in (0, 8, 16, 24)]
    assert all(not a & b for a, b in combinations(colors, 2))
    assert all(not any(square(abs(x-y)) for x in a for y in a) for a in colors)
    shifted_contact = False
    for i, j in combinations(range(7), 2):
        distance = (j-i)*34**2
        offsets = [t for t in range(-29, 30) if square(distance+t)]
        assert len(offsets) <= 1
        total = sum(square(distance+y-x) for a, b in product(colors, repeat=2)
                    for x in a for y in b)
        assert Fraction(total, 16) <= Fraction(3, 4)
        shifted_contact |= bool(total and offsets != [0])
    assert shifted_contact
    print("Independent color bound verified on all 21 window pairs, including nonzero offsets")


if __name__ == "__main__":
    main()
