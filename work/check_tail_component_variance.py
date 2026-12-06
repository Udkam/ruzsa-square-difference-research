"""Exact checks for the complete I_92 -> I_97 tail and a switching variance identity."""

from collections import Counter
from fractions import Fraction
from math import isqrt

from check_first_square_capacity_increment import clique_search


def square_edges(width):
    return [
        sum(1 << y for y in range(width) if y != x and isqrt(abs(y-x))**2 == abs(y-x))
        for x in range(width)
    ]


def components(mask, edges):
    while mask:
        source = mask & -mask
        seen = current = source
        while current:
            vertex = current & -current
            current ^= vertex
            children = edges[vertex.bit_length() - 1] & mask & ~seen
            current |= children
            seen |= children
        yield seen
        mask ^= seen


def big_check():
    _, cliques, extendable = clique_search(97)
    old_domain, new_domain = (1 << 92) - 1, (1 << 97) - 1
    assert not extendable(old_domain, 24) and not extendable(new_domain, 25)
    old = list(cliques(old_domain, 23))
    new = list(cliques(new_domain, 24))
    assert len(old) == 4 and len(new) == 13
    assert all(a & 1 for a in old + new)
    tail = (1 << 94) | (1 << 96)
    assert all((a & ~old_domain) == tail for a in new)
    edges = square_edges(97)
    counts = Counter()
    for a in old:
        assert all(edges[y] & a for y in range(92, 97))
        for b in new:
            component, = [c for c in components(a ^ b, edges) if c & tail]
            assert component & tail == tail
            current = 1 << 94
            seen = current
            distance = 0
            while not current & (1 << 96):
                neighbors = 0
                while current:
                    vertex = current & -current
                    current ^= vertex
                    neighbors |= edges[vertex.bit_length() - 1]
                current = neighbors & component & ~seen
                assert current
                seen |= current
                distance += 1
            assert distance == 4
            counts[component.bit_count()] += 1
    assert counts == {25: 2, 27: 6, 29: 8, 31: 11, 33: 10, 35: 8, 37: 4, 39: 3}
    print("I92 to I97: 4 old, 13 new maxima, all pinned at 0; all 52 component sizes and distances pass.")


def variance_check():
    count = 0
    for width in range(3, 10):
        edges = square_edges(width)
        full = [m for m in range(1 << width) if all(
            not (m >> x & 1) or not (m & edges[x]) for x in range(width)
        )]
        for tail_width in range(1, min(width, 5)):
            first = width - tail_width
            tail = ((1 << tail_width)-1) << first
            old = [m for m in full if not (m & tail)]
            for activity in (Fraction(1, 2), Fraction(1), Fraction(2)):
                weight = {m: activity**m.bit_count() for m in full}
                full_z = sum(weight.values())
                value = {a: sum((-1)**x * (x+1) for x in range(first, width) if a >> x & 1) for a in full}
                first_moment = sum(weight[a]*value[a] for a in full)
                second_moment = sum(weight[a]*value[a]**2 for a in full)
                rhs = full_z*second_moment-first_moment**2
                mixed = full_switch = 0
                for a in full:
                    for b in full:
                        parts = [c & tail for c in components(a ^ b, edges) if c & tail]
                        energy = sum((value[c & a]-value[c & b])**2 for c in parts)
                        contribution = weight[a]*weight[b]*energy
                        if not (a & b & tail) and all(not(c & a and c & b) for c in parts):
                            full_switch += contribution
                        if a in old:
                            mixed += 2**len(parts)*contribution
                assert mixed == full_switch and mixed <= 2*rhs
                count += 1
    print(f"{count} finite signed weighted covariance restrictions pass exactly.")


if __name__ == "__main__":
    variance_check()
    big_check()
