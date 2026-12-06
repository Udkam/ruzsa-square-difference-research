"""Check the pair-cost identity by computing independent sets of an integer square graph."""
from functools import cache
from itertools import combinations
from math import isqrt


def square_gap(x, y):
    d = abs(x-y)
    return d != 0 and isqrt(d)**2 == d


def candidates(length, y, target):
    d = 2+y-target
    scale = isqrt(length)
    for m in range((scale+61)//62, scale//61+1):
        if m % 2 == 0:
            continue
        for residue in range(m):
            if (residue*residue+d) % m:
                continue
            u = 8*m+residue
            if (u+d) % 2 == 0:
                u += m
            v = (u*u+d)//m
            assert v % 2 == 1
            r, s = (v+m)//2, (v-m)//2
            assert r*r-s*s-u*u == d
            yield y-r*r, target-1-s*s


def build_instance(length, exterior, weighted_edges):
    states, labels = [], []
    for (y, target), multiplicity in weighted_edges.items():
        planted = 0
        for x, z in candidates(length, y, target):
            new = [x, x+1, z, z+1]
            assert len(set(new)) == 4 and not square_gap(x, z)
            if any(a == b or square_gap(a, b) for a in states for b in new):
                continue
            states.extend(new)
            labels.extend([x, z])
            planted += 1
            if planted == multiplicity:
                break
        assert planted == multiplicity, (y, target, planted)
    for x in range(50):
        if all(x != y and not square_gap(x, y) for y in states + exterior) and all(
            x+1 != y and not square_gap(x+1, y) for y in states + exterior
        ):
            labels.append(x)
            states.extend([x, x+1])
    assert all(not square_gap(x, y) for x, y in combinations(labels, 2))
    return labels, states


def independent_set_solver(points):
    neighbors = []
    for x in points:
        neighbors.append(sum(1 << j for j, y in enumerate(points) if square_gap(x, y)))

    @cache
    def maximum(mask):
        if not mask:
            return 0
        start = mask & -mask
        component = 0
        pending = start
        while pending:
            bit = pending & -pending
            pending ^= bit
            component |= bit
            pending |= neighbors[bit.bit_length()-1] & mask & ~component
        if component != mask:
            return maximum(component) + maximum(mask ^ component)
        return max(maximum(mask ^ start),
                   1 + maximum(mask & ~(neighbors[start.bit_length()-1] | start)))
    return maximum


def check(length, exterior, weights):
    labels, states = build_instance(length, exterior, weights)
    solver = independent_set_solver(states)
    tested, largest = 0, 0
    for mask in range(1 << len(exterior)):
        selected = {x for i, x in enumerate(exterior) if mask >> i & 1}
        if any(square_gap(x, y) for x, y in combinations(selected, 2)):
            continue
        remaining = sum(1 << i for i, x in enumerate(states)
                        if all(not square_gap(x, y) for y in selected))
        actual = len(selected) + solver(remaining)
        expected = len(labels) + len(selected) - sum(
            w for (y, z), w in weights.items() if y in selected and z in selected)
        assert actual == expected, (selected, actual, expected)
        tested += 1
        largest = max(largest, actual)
    return len(labels), tested, largest


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so the integer checks are active.")
    length = 10**10
    exterior = list(range(length, length+7))
    edges = [e for e in combinations(exterior, 2) if not square_gap(*e)]
    complete = {e: 1 for e in edges}
    weighted = {e: 1 + i % 2 for i, e in enumerate(edges) if i % 3 != 0}
    n, tested, largest = check(length, exterior, complete)
    assert largest == n+1
    print("complete graph on jointly usable pairs", n, "labels,", tested,
          "exterior sets, maximum", largest)
    print("selected weighted pairs: labels, exterior sets, maximum",
          check(length, exterior, weighted))
