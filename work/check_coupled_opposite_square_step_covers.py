"""Check the coupled cut graph and simultaneous anchor erasure on exact hosts."""

from itertools import combinations
from math import isqrt

from check_first_square_capacity_increment import clique_search
from check_opposite_square_step_windows import square


def menu(n, caps):
    jumps = [u for u in range(2, n + 1) if caps[u] > caps[u - 1]]
    return [(b, r, u, v) for k in range(1, isqrt(n) + 1) for r in (k * k,)
            for u in jumps for v in jumps for b in (r * (v - 1),)
            if r <= u and b + u == n]


def cut_capacity(cuts, weights):
    return max(sum(weights[i] for i in row)
               for size in range(len(cuts) + 1)
               for row in combinations(range(len(cuts)), size)
               if not any(square(abs(cuts[i][0] - cuts[j][0])) for i, j in combinations(row, 2)))


def pins(points, b, r, u, v, caps):
    right = {0} if sum(x in points for x in range(b, b + u)) == caps[u] else set()
    left = {j for j in range(r) if sum(j + r * k in points for k in range(v)) == caps[v]}
    return right, left


def check_host(points, n, caps, cuts):
    rmax = max(r for _, r, _, _ in cuts)
    left_labels = points & set(range(rmax))
    right_labels = {0} if n - 1 in points else set()
    assert not (left_labels & right_labels)
    demands = []
    actual = []
    strip_checks = 0
    for b, r, u, v in cuts:
        right, left = pins(points, b, r, u, v, caps)
        lp = max(0, len(points) - caps[b] - caps[u] + 1)
        lm = max(0, len(points) - caps[n - b - r] - r * (caps[v] - 1))
        assert lp <= len(right) and lm <= len(left)
        demands.append(lp + lm)
        actual.append(len(right) + len(left))
        assert right <= right_labels and left <= left_labels
        anchors = {b + j for j in right | left}
        assert anchors <= points and len(anchors) <= caps[r]
        assert pins(points - anchors, b, r, u, v, caps) == (set(), set())
        for hr in (1, u // 2):
            for hl in (1, v // 2):
                strips = set(range(b, b + hr)) | set(range(b + r - r * hl, b + r))
                remaining = points - strips
                assert len(points) - len(remaining) <= caps[hr] + caps[r * hl]
                assert sum(x in remaining for x in range(b, n)) <= caps[u - hr]
                assert all(sum(j + r * k in remaining for k in range(v)) <= caps[v - hl]
                           for j in range(r))
                strip_checks += 1
    cut_weights = dict(zip(cuts, range(1, len(cuts) + 1)))
    left_capacity = 0
    for j in left_labels:
        eligible = [cut for cut in cuts if j < cut[1]]
        left_capacity += cut_capacity(eligible, [cut_weights[cut] for cut in eligible])
    cap = cut_capacity(cuts, list(cut_weights.values()))
    required_weight = sum(cut_weights[c] * demand for c, demand in zip(cuts, demands))
    actual_weight = sum(cut_weights[c] * count for c, count in zip(cuts, actual))
    assert required_weight <= actual_weight <= len(right_labels) * cap + left_capacity
    return strip_checks


def main():
    _, cliques, exists = clique_search(50)
    caps = [0]
    for n in range(1, 51):
        caps.append(caps[-1] + exists((1 << n) - 1, caps[-1] + 1))
    checked = 0
    erasures = strip_checks = 0
    for n, size, offsets, independence in (
        (26, 10, (5, 8, 10, 15, 20), 5),
        (50, 14, (2, 7, 12, 15, 32, 34, 37, 42, 47), 7),
    ):
        assert caps[n] == size and square(n - 1)
        cuts = sorted({cut[0]: cut for cut in sorted(menu(n, caps), key=lambda cut: cut[1])}.values())
        assert tuple(b for b, _, _, _ in cuts) == offsets
        assert cut_capacity(cuts, [1] * len(cuts)) == independence
        active_left = {b for b, r, _, v in cuts if size > caps[n - b - r] + r * (caps[v] - 1)}
        assert active_left == ({20} if n == 26 else set())
        assert not any(size - caps[b] - caps[u] + 1 > 0 for b, _, u, _ in cuts)
        for mask in cliques((1 << n) - 1, size):
            strip_checks += check_host({x for x in range(n) if mask >> x & 1}, n, caps, cuts)
            checked += 1
            erasures += len(cuts)
    print(f"{checked} exact-host joint inequalities, {erasures} anchor erasures and {strip_checks} strip checks")
    print("Width 26: five independent cut offsets, active demand. Width 50: nine offsets, independence seven, zero demand.")


if __name__ == "__main__":
    main()
