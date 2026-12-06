from collections import Counter
from math import isqrt

from check_first_square_capacity_increment import clique_search


def exact_intervals(limit):
    _, cliques, extendable = clique_search(limit)
    capacities = [0]
    hosts = [set()]
    for n in range(1, limit + 1):
        interval = (1 << n) - 1
        capacity = capacities[-1] + extendable(interval, capacities[-1] + 1)
        packed = next(cliques(interval, capacity))
        capacities.append(capacity)
        hosts.append({x for x in range(n) if (packed >> x) & 1})
    return capacities, hosts


def crossing_edges(old, shift, cut, minimum):
    shifted = {x + shift for x in old}
    red, blue = old - shifted, shifted - old
    edges = {}
    for left, right in ((red, blue), (blue, red)):
        for x in left:
            if x >= cut:
                continue
            edges.setdefault(x, set()).update(
                y for y in right
                if y >= cut and y - x > minimum and isqrt(y - x) ** 2 == y - x
            )
    return edges, red


def maximum_matching(edges):
    matched = {}

    def augment(x, seen):
        for y in edges[x]:
            if y in seen:
                continue
            seen.add(y)
            if y not in matched or augment(matched[y], seen):
                matched[y] = x
                return True
        return False

    for x in edges:
        augment(x, set())
    return [(x, y) for y, x in matched.items()]


def disjoint_old_labels(edges, red, shift):
    used = set()
    for x, y in edges:
        a = x if x in red else x - shift
        b = y if y in red else y - shift
        assert a != b
        if a not in used and b not in used:
            used.update((a, b))
            yield shift, isqrt(y - x), a, b


def distinct(rows):
    result = []
    used_shifts, used_roots, used_labels = set(), set(), set()
    for h, r, a, b in rows:
        if h in used_shifts or r in used_roots or a in used_labels or b in used_labels:
            continue
        used_shifts.add(h)
        used_roots.add(r)
        used_labels.update((a, b))
        result.append((h, r, a, b))
    return result


if __name__ == "__main__":
    D, hosts = exact_intervals(90)

    def curvature(n, h):
        return 2 * D[n] - D[n - h] - D[n + h]

    changes = 0
    sharp_changes = 0
    cuts = 0
    rainbow = 0
    for n in range(2, 46):
        for h in range(n + 1):
            for d in range(1, n - h + 1):
                change = abs(curvature(n, h + d) - curvature(n, h))
                assert change <= D[d]
                changes += 1
                sharp_changes += change == D[d]
        for h in range(1, n + 1):
            k = curvature(n, h)
            if k <= 2:
                continue
            for u in (1, 2, 4):
                if k <= 2 * D[u]:
                    continue
                for t in range(h, n + 1):
                    edges, _ = crossing_edges(hosts[n], h, t, u)
                    assert len(maximum_matching(edges)) >= k - 2 * D[u]
                    cuts += 1
            for u in (1, 2, 3, 5):
                if h + u - 1 > n or k <= 3 * D[u]:
                    continue
                m = (k - 3 * D[u] + 2) // 3
                shifts = [j for j in range(h, h + u) if isqrt(j) ** 2 != j]
                if not shifts:
                    continue
                for t in {h + u - 1, n, (n + h + u - 1) // 2}:
                    rows = []
                    for j in shifts:
                        edges, red = crossing_edges(hosts[n], j, t, u)
                        choices = list(disjoint_old_labels(maximum_matching(edges), red, j))
                        assert len(choices) >= m
                        rows.extend(choices[:m])
                    roots = Counter(r for _, r, _, _ in rows)
                    cap = 2 * D[t] * D[u]
                    assert all(count <= cap for count in roots.values())
                    assert len(distinct(rows)) * (m + 2 * len(shifts) + cap) >= len(rows)
                    rainbow += 1
    print(f"Signed curvature checks: {changes} ({sharp_changes} attain D(d))")
    print(f"Positive long-edge cut matching checks: {cuts}")
    print(f"Actual rainbow row checks: {rainbow}")
