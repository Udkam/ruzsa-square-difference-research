"""Verify integer square interfaces and exact repair using finite path counts."""

from fractions import Fraction
from itertools import combinations
from math import isqrt


def is_square(value):
    return value > 0 and isqrt(value) ** 2 == value


def interface(left, right, h):
    edges = [(a, len(left)+j) for a in range(len(left))
             for j, y in enumerate(right) if is_square(h+y-left[a])]
    return edges


def legal(bank):
    return all(not is_square(abs(a-b)) for a, b in combinations(bank, 2))


def component_paths(size, edges):
    adjacency = [[] for _ in range(size)]
    for a, b in edges:
        adjacency[a].append(b)
        adjacency[b].append(a)
    assert all(len(row) <= 2 for row in adjacency)
    paths, visited = [], set()
    for start in range(size):
        if start in visited or len(adjacency[start]) == 2:
            continue
        path = []
        current, previous = start, None
        while current is not None:
            assert current not in visited
            visited.add(current)
            path.append(current)
            onward = [v for v in adjacency[current] if v != previous]
            previous, current = current, onward[0] if onward else None
        paths.append(path)
    assert len(visited) == size, "full graph contains a cycle"
    return paths


def exhaustive_geometry():
    cases = 0
    long_segments = 0
    for n in range(2, 36):
        bank = list(range(n))
        threshold = max(n, n-1 + ((n-1)**2 + 15)//16)
        for h in range(threshold, n*n//3 + n + 1):
            paths = component_paths(2*n, interface(bank, bank, h))
            for path in paths:
                for start in range(len(path)-8):
                    first, last = path[start], path[start+8]
                    assert (first < n) == (last < n) and abs(first-last) == 4
                    long_segments += 1
            cases += 1
    print(f"{cases} full intervals were linear forests; {long_segments} eight-edge segments had gap 4")


def exact_vertex_cover(size, edges):
    for count in range(size+1):
        for choice in combinations(range(size), count):
            removed = set(choice)
            if all(a in removed or b in removed for a, b in edges):
                return count


def six_cycle_and_parity():
    for r in (6, 10, 34, 102):
        left = [0, 2*r-1, 4*r]
        right = [0, 2*r+1, 4*r]
        assert legal(left) and legal(right)
        edges = interface(left, right, r*r)
        assert len(edges) == 6 and all(sum(v in edge for edge in edges) == 2 for v in range(6))
    r = 71  # r = 3 mod 17
    bank = [0, 2, 2*r-1, 2*r+1]
    assert legal(bank)
    edge_list = interface(bank, bank, r*r)
    assert len(edge_list) == 7
    assert [len(p) for p in component_paths(8, edge_list)] == [8]
    sums = [0, 0]
    conditional_sums = [0, 0]
    for mask in range(256):
        edges = [(a, b) for a, b in edge_list if mask >> a & 1 and mask >> b & 1]
        paths = component_paths(8, edges)
        counts = [sum(max(0, len(path)-j) for path in paths) for j in range(1, 8)]
        repair = exact_vertex_cover(8, edges)
        assert sum((-1)**i*c for i, c in enumerate(counts)) == repair
        sums[mask.bit_count() % 2] += repair
        # The endpoint on the right is the vertex of that bank of degree one.
        endpoint = next(v for v in range(4, 8) if sum(v in edge for edge in edge_list) == 1)
        if mask >> 4 == (15 ^ (1 << (endpoint-4))):
            conditional_sums[(mask & 15).bit_count() % 2] += repair
    assert Fraction(sums[0]-sums[1], 128) == Fraction(1, 128)
    assert abs(Fraction(conditional_sums[0]-conditional_sums[1], 8)) == Fraction(1, 8)
    for mask in range(255):
        counts = [0, 0]
        for occupied in range(256):
            if occupied & mask == mask:
                counts[occupied.bit_count() % 2] += 1
        assert counts[0] == counts[1]
    print("four real six-cycles checked; all 256 eight-site repairs checked, parity gaps 1/128 and 1/8")


def disjoint_copies():
    seed = [0, 2, 5, 7, 10]
    assert legal(seed)
    for d in (1, 3, 15):
        q = (34*d)**2
        r = 17*(10*q) + 3
        bank = [0, 2, 2*r-1, 2*r+1]
        coordinates = [q*e+a for e in seed for a in bank]
        assert len(set(coordinates)) == 4 * len(seed) and legal(coordinates)
        edges = interface(coordinates, coordinates, r*r)
        assert len(edges) == 7*len(seed)
        assert all(a//4 == (b-len(coordinates))//4 for a, b in edges)
        assert all(len(path) == 8 for path in component_paths(2*len(coordinates), edges))
    print("three moduli checked for simultaneous planted copies, including every actual cross edge")


def critical_error():
    seed = [0, 2, 5, 7, 10]
    assert legal(seed)
    for d in (1, 3, 15):
        q = (4*d)**2
        r = 400*q + 2
        left = [q*e+a for e in seed for a in (0, 2*r-1, 4*r)]
        right = [q*e+b for e in seed for b in (0, 2*r+1, 4*r)]
        assert legal(left) and legal(right)
        edges = interface(left, right, r*r)
        assert len(edges) == 6*len(seed)
        assert all(a//3 == (b-len(left))//3 for a, b in edges)
        adjacency = [set() for _ in (left+right)]
        for a, b in edges:
            adjacency[a].add(b)
            adjacency[b].add(a)
        assert all(len(row) == 2 for row in adjacency)
        paths = [(v,) for v in range(len(adjacency))]
        counts = []
        for _ in range(7):
            paths = [path + (w,) for path in paths for w in adjacency[path[-1]] if w not in path]
            counts.append(len(paths)//2)
        predicted = sum((-1)**j*c for j, c in enumerate(counts))
        base_edges = [(a, b-len(left)+3) for a, b in edges if a < 3]
        true_cost = exact_vertex_cover(6, base_edges) * len(seed)
        assert predicted == 6*len(seed) and true_cost == 3*len(seed)
    print("three critical-window packings verified: five isolated six-cycles each, predicted 30 vs exact 15")


if __name__ == "__main__":
    exhaustive_geometry()
    six_cycle_and_parity()
    disjoint_copies()
    critical_error()
