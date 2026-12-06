from collections import deque
from math import isqrt

from check_first_square_capacity_increment import clique_search
from check_stable_thin_wing_square_cuts import exact_intervals


def positive_square(value):
    return value > 0 and isqrt(value) ** 2 == value


def directed_paths(host, n, h):
    labels = sorted(host)
    m = len(labels)
    source, sink = 2 * m, 2 * m + 1
    graph = [{} for _ in range(2 * m + 2)]
    outgoing = [[] for _ in graph]

    def connect(a, b, capacity):
        graph[a][b] = capacity
        graph[b][a] = 0
        outgoing[a].append(b)

    for i, x in enumerate(labels):
        connect(2 * i, 2 * i + 1, 1)
        if x < h:
            connect(source, 2 * i, m + 1)
        if x >= n - h:
            connect(2 * i + 1, sink, m + 1)
        for j, y in enumerate(labels):
            if i != j and positive_square(abs(x + h - y)):
                connect(2 * i + 1, 2 * j, m + 1)

    def route(edges):
        parent = {source: source}
        queue = deque([source])
        while queue and sink not in parent:
            a = queue.popleft()
            for b in edges(a):
                if b not in parent:
                    parent[b] = a
                    queue.append(b)
        if sink not in parent:
            return []
        path = [sink]
        while path[-1] != source:
            path.append(parent[path[-1]])
        return list(reversed(path))

    size = 0
    while path := route(lambda a: (b for b, c in graph[a].items() if c)):
        size += 1
        for a, b in zip(path, path[1:]):
            graph[a][b] -= 1
            graph[b][a] += 1

    paths = []
    for _ in range(size):
        path = route(lambda a: (b for b in outgoing[a] if graph[b][a]))
        assert path
        for a, b in zip(path, path[1:]):
            graph[b][a] -= 1
        paths.append([labels[i // 2] for i in path[1:-1] if i % 2 == 0])
    return paths


def verify_paths(paths, host, n, h):
    selected = [x for path in paths for x in path]
    assert len(set(selected)) == len(selected)
    for path in paths:
        physical = [z for x in path for z in (x, x + h)]
        assert set(path) <= host and path[0] < h and path[-1] >= n - h
        assert len(physical) == len(set(physical))
        assert all(positive_square(abs(x - y)) for x, y in zip(physical, physical[1:]))
    checked_cuts = 0
    for cut in range(h, n - h + 1):
        for path in paths:
            gaps = [y - x for x, y in zip(path, path[1:]) if x < cut <= y]
            assert any(gap >= 2 * isqrt(h) - 1 for gap in gaps)
        checked_cuts += 1
    return checked_cuts


def main():
    limit = 90
    capacities, hosts = exact_intervals(limit)
    _, cliques, feasible = clique_search(limit)
    samples = cuts = strict = 0
    first_example = None
    interior_example = None
    all_host_minimum = {}
    for n in range(2, 71):
        interval = (1 << n) - 1
        host_list = [hosts[n]]
        if n <= 35:
            host_list = [{x for x in range(n) if mask >> x & 1}
                         for mask in cliques(interval, capacities[n])]
        for host in host_list:
            for q in range(1, isqrt(min(n - 1, limit - n)) + 1):
                h = q * q
                paths = directed_paths(host, n, h)
                cut = len(paths)
                overlap = {x for x in (host | {x + h for x in host}) if h <= x < n}
                mask = sum(1 << x for x in overlap)
                optimum = len(host) - cut
                assert feasible(mask, optimum) and not feasible(mask, optimum + 1)
                delta = capacities[n] - capacities[n - h]
                curvature = delta - (capacities[n + h] - capacities[n])
                assert cut >= delta
                if n <= 35 and 2 * h < n:
                    previous = all_host_minimum.get((n, h), len(host))
                    all_host_minimum[n, h] = min(previous, cut)
                cuts += verify_paths(paths, host, n, h)
                samples += 1
                if delta > max(0, curvature):
                    strict += 1
                    if first_example is None:
                        first_example = (n, h, (capacities[n - h], capacities[n], capacities[n + h]),
                                         sorted(host), paths)
                if interior_example is None and 2 * h < n and delta > 0 and curvature <= 0:
                    interior_example = (n, h, (capacities[n - h], capacities[n], capacities[n + h]),
                                        sorted(host), paths)

    planted = 0
    planted_paths = 0
    for r in (6, 10, 18, 30, 48):
        for q in range(1, isqrt(r) + 1):
            h = q * q
            d = r * r + h
            n = d + h
            wings = hosts[h] | {x + d for x in hosts[h]}
            old = {x for x in hosts[min(n, limit)] if h <= x < n - h}
            survivors = {x for x in old if all(not positive_square(abs(x - y)) for y in wings)}
            host = survivors | wings
            assert not any(positive_square(y - x) for y in host for x in host if x < y)
            paths = directed_paths(host, n, h)
            assert len(paths) == capacities[h]
            assert all(positive_square(y - x - h) for x, y in zip(sorted(hosts[h]),
                                                                   sorted(z + d for z in hosts[h])))
            planted += 1
            planted_paths += len(paths)

    print(f"{samples} exact host-shift pairs, {cuts} internal cuts, {strict} strictly stronger bounds")
    print("first strict example", first_example)
    print("interior example with nonpositive curvature", interior_example)
    strict_minimum = [(n, h, capacities[n] - capacities[n - h], cut)
                      for (n, h), cut in sorted(all_host_minimum.items())
                      if cut > capacities[n] - capacities[n - h]]
    print("strict cuts even after minimization over all exact hosts", strict_minimum[:8])
    print(f"{planted} planted pairs, {planted_paths} directed paths, all cuts saturate D(h)")


if __name__ == "__main__":
    main()
