"""Check the short two-sided exterior exchange formula on real square graphs."""

from math import isqrt
from random import Random


def edge(x, y):
    distance = abs(y - x)
    return 0 < distance == isqrt(distance) ** 2


def legal(points):
    ordered = sorted(points)
    return all(not edge(x, y) for i, x in enumerate(ordered) for y in ordered[i+1:])


def independent_subsets(points):
    if not points:
        yield frozenset()
        return
    first, *rest = points
    yield from independent_subsets(rest)
    for selection in independent_subsets([z for z in rest if not edge(first, z)]):
        yield selection | {first}


def exterior(length, left, right):
    return list(range(-left, 0)) + list(range(length, length + right))


def brute_gain(interior, outside):
    return max(len(added) - sum(any(edge(x, y) for y in added) for x in interior)
               for added in independent_subsets(list(outside)))


def compact_gain(interior, length, left, right, master=None):
    usable = set(exterior(length,left,right))
    left,right = (left,right) if master is None else master
    outside = exterior(length,left,right)
    near = set()
    deep = set()
    for x in interior:
        if x + 1 >= ((left + 1)//2) ** 2 and length - x >= ((right + 1)//2) ** 2:
            deep.add(x)
        else:
            near.add(x)
    edges = []
    stubs = []
    graph = {y: set() for y in outside}
    for x in deep:
        neighbours = [y for y in outside if edge(x, y)]
        assert sum(y < 0 for y in neighbours) <= 1
        assert sum(y >= length for y in neighbours) <= 1
        if len(neighbours) == 1:
            stubs.extend(neighbours)
        if len(neighbours) == 2:
            y, z = neighbours
            assert z - y == isqrt(x-y)**2 + isqrt(z-x)**2
            edges.append((y, z))
            graph[y].add(z)
            graph[z].add(y)
    available = set(outside)
    trees = []
    while available:
        root = available.pop()
        component = {root}
        stack = [root]
        while stack:
            vertex = stack.pop()
            new = graph[vertex] & available
            component.update(new)
            available.difference_update(new)
            stack.extend(new)
        if (component <= usable and not component.intersection(stubs)
                and sum(y in component for y, _ in edges) == len(component)-1
                and legal(component)):
            trees.append(frozenset(component))

    def optimize(remaining, selected, covered, count):
        if not remaining:
            return count - len(covered)
        first, *rest = remaining
        best = optimize(rest, selected, covered, count)
        if all(not edge(x, y) for x in selected for y in first):
            additional = {x for x in near if any(edge(x,y) for y in first)}
            best = max(best, optimize(rest, selected | first, covered | additional, count+1))
        return best

    return optimize(trees, frozenset(), set(), 0), trees


if __name__ == "__main__":
    assert [max(map(len, independent_subsets(list(range(n))))) for n in (4,5,6)] == [2,2,3]
    assert compact_gain({0,2},4,1,1) == (1,[frozenset({-1,4})])
    assert compact_gain({0,2},4,0,1)[0] == compact_gain({0,2},4,1,0)[0] == 0
    assert compact_gain({0,8},9,1,1) == (0,[])
    checked = 0
    for n in range(1,12):
        for A in independent_subsets(list(range(n))):
            for left,right in ((0,3),(3,0),(2,2),(1,3),(4,4)):
                assert compact_gain(A,n,left,right)[0] == brute_gain(A,exterior(n,left,right))
                checked += 1
    rng = Random(1180468966)
    for _ in range(256):
        n = rng.randrange(35,1050)
        order = list(range(n))
        rng.shuffle(order)
        A = set()
        for x in order:
            if rng.randrange(4) == 0 and all(not edge(x,y) for y in A):
                A.add(x)
        left,right = rng.randrange(0,8),rng.randrange(0,8)
        assert compact_gain(A,n,left,right)[0] == brute_gain(A,exterior(n,left,right))
        checked += 1
        assert compact_gain(A,n,left,right,(7,7))[0] == brute_gain(A,exterior(n,left,right))
    print(f"{checked} exact comparisons and 256 fixed-master-window comparisons")
