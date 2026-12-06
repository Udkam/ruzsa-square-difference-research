"""Check short-translation averaging, a DFS path and the two real exterior leaves."""

from collections import Counter, defaultdict
from math import isqrt


def square(d):
    return isqrt(abs(d)) ** 2 == abs(d)


def independent(points):
    return len(points) == len(set(points)) and not any(
        square(x - y) for i, x in enumerate(points) for y in points[:i])


def longest_dfs_stack(graph):
    visited = set()
    best = []
    for start in graph:
        if start in visited:
            continue
        visited.add(start)
        stack = [(start, iter(graph[start]))]
        while stack:
            item = next(stack[-1][1], None)
            if item is None:
                stack.pop()
            elif item not in visited:
                visited.add(item)
                stack.append((item, iter(graph[item])))
                if len(stack) > len(best):
                    best = [node for node, _ in stack]
    return best


def verify_paths():
    length = 60_000
    width = isqrt(isqrt(length**3))
    digits = [5*i + a for i in range(5) for a in (0, 2)]
    seed = [a + 25*b + 625*c for a in digits for b in digits for c in digits]
    assert independent(seed)
    left = [z+1000 for z in seed if (z+1000) % 7 == 0]
    unshifted = [z+34_000 for z in seed if (z+34_000) % 7 == 0]
    shifts = list(range(1, 4*isqrt(length), 7))
    votes = Counter()
    for u in left:
        for v in unshifted:
            gap = v - u
            for r in range(isqrt(gap) + 1, isqrt(gap + shifts[-1]) + 1):
                t = r*r - gap
                if t % 7 == 1:
                    votes[t] += 1
    # This above-average shift gives a path with extra true cross-edges.
    shift = 309
    count = votes[shift]
    assert count >= sum(votes.values()) / len(shifts)
    right = [v + shift for v in unshifted]
    graph = defaultdict(list)
    for u in left:
        for v in right:
            if square(v-u):
                graph[u].append(v)
                graph[v].append(u)
    assert sum(map(len, graph.values())) == 2*count
    path = longest_dfs_stack(graph)
    if path[0] % 7 != 0:
        path = path[1:]
    if path[-1] % 7 != 0:
        path = path[:-1]
    assert len(path) >= 9 and len(set(path)) == len(path)
    assert all(square(u-v) for u, v in zip(path, path[1:]))
    leaves = []
    for u in (path[0], path[-1]):
        candidates = [u+s*s for s in range(isqrt(length-u-1) + 1,
                                           isqrt(length+width-u-1)+1)
                      if s % 7 == 2]
        leaves.append(next(y for y in candidates if all(not square(y-z) for z in leaves)))
    larger = [leaves[0]] + path + [leaves[1]]
    assert min(leaves) >= length and max(leaves) < length + width
    assert independent(path[::2]) and independent(larger[::2])
    assert len(larger[::2]) - len(path[::2]) == 1
    assert len(path[::2]) - len(path[1::2]) == 1
    extra = sum(square(u-v) for i, u in enumerate(larger)
                for j, v in enumerate(larger[:i]) if j+1 < i)
    assert extra >= 2
    print("integer carriers and short shift:", len(left), len(right), shift, count,
          "square edges; path vertices:", len(path), "additional cross-edges:", extra,
          "leaves:", leaves)


def verify_small_interval_maxima():
    from check_first_square_capacity_increment import clique_search
    _, cliques, _ = clique_search(121)
    e = next(cliques((1 << 92) - 1, 23))
    f = next(cliques((1 << 121) - 1, 29))
    left = [i for i in range(42) if (e >> i) & 1]
    unshifted = [i for i in range(45, 81) if (f >> i) & 1]
    candidates = []
    for t in range(12):
        g = defaultdict(list)
        for u in left:
            for v in unshifted:
                if square(v+t-u):
                    g[u].append(v+t)
                    g[v+t].append(u)
        candidates.append((len(longest_dfs_stack(g)), t))
    best, t = max(candidates)
    assert best >= 3
    print("actual I_92 and I_121 maxima: shift", t, "path vertices", best)


if __name__ == "__main__":
    verify_paths()
    verify_small_interval_maxima()
