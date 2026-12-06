"""Check both true interfaces and a common integer amplification of an exact peak."""

from itertools import combinations
from math import isqrt

from check_first_square_capacity_increment import clique_search


def edge(a, b):
    gap = abs(a-b)
    return bool(gap) and isqrt(gap)**2 == gap


def interface(left, right):
    assert max(left) < min(right)
    assert all(not edge(x, y) for shore in (left, right) for x, y in combinations(shore, 2))
    neighbors = [sum(1 << j for j, y in enumerate(right) if edge(x, y)) for x in left]
    rows = set()
    coeff = [0]*(len(left)+len(right)+1)
    for old in range(1 << len(left)):
        forbidden = 0
        for i, mask in enumerate(neighbors):
            if old >> i & 1:
                forbidden |= mask
        rows.add(forbidden)
        for new in range(1 << len(right)):
            if not (new & forbidden):
                coeff[old.bit_count()+new.bit_count()] += 1
    while not coeff[-1]:
        coeff.pop()
    return len(rows), coeff


def square_polynomial(poly):
    result = [0]*(2*len(poly)-1)
    for i, a in enumerate(poly):
        for j, b in enumerate(poly):
            result[i+j] += a*b
    return result


def main():
    cases = [
        ((0, 15), (16, 64), 2, [1, 4, 2]),
        ((0, 15), (16, 62), 2, [1, 4, 4, 1]),
        ((0, 15, 3, 8), (16, 64, 67, 21), 4, [1, 8, 23, 30, 18, 4]),
        ((0, 15, 3, 8), (16, 64, 36, 31), 4, [1, 8, 22, 28, 18, 6, 1]),
    ]
    _, cliques, extendable = clique_search(64)
    all_sites = (1 << 64)-1
    peak = next(cliques(all_sites, 16))
    assert not extendable(all_sites, 17)
    q, tags = 13, (11, 13)
    assert all(peak >> t & 1 for t in tags)
    for left, right, rank, poly in cases:
        assert interface(left, right) == (rank, poly)
        sites = [(a, t) for a in (*left, *right) for t in tags]
        for (a, t), (b, u) in combinations(sites, 2):
            assert edge(q*q*a+t, q*q*b+u) == (t == u and edge(a, b))
        lifted_left = tuple(q*q*a+t for a in left for t in tags)
        lifted_right = tuple(q*q*a+t for a in right for t in tags)
        assert interface(lifted_left, lifted_right) == (rank**2, square_polynomial(poly))
    print("Four original independence polynomials and ranks pass.")
    print("D(64)=16; common q=13, tags 11 and 13; every physical pair, four squared polynomials and ranks pass.")


if __name__ == "__main__":
    main()
