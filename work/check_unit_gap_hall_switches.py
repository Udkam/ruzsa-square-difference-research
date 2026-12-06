"""Exact two-phase Hall certificates with many unscaled square-free replicas."""

from itertools import combinations, product
from math import isqrt
from random import Random

from check_directed_class_path_covers import two_layers
from check_stable_thin_wing_square_cuts import exact_intervals, maximum_matching


GADGET = frozenset((0, 2, 5, 8, 13, 19, 26, 32, 37, 40, 45, 47, 50, 52, 58, 60))
MARKS = {1: (45, 40), 2: (58, 52)}
FIBRE_GADGET = frozenset((1, 3, 6, 9, 14, 16, 21, 27, 29, 35, 40, 47, 53, 59, 61, 64, 66, 74, 81, 88))
FIBRE_MARKS = {5: (81, 27), 8: (81, 9)}


def conflict(a, b):
    d = abs(a - b)
    return isqrt(d) ** 2 == d


def cuts_for_gadget(gadget, marks):
    labels = sorted(gadget)
    bit = {x: 1 << i for i, x in enumerate(labels)}
    optima = {}
    for h, (tail, head) in marks.items():
        graph = two_layers(gadget, h)
        assert len(maximum_matching(graph)) == len(labels) and head in graph[tail]
        masks = [sum(bit[b] for b in graph[a]) for a in labels]
        neighbours = [0] * (1 << len(labels))
        tight_blockers = set()
        for cut in range(1, len(neighbours)):
            least = cut & -cut
            row = least.bit_length() - 1
            neighbours[cut] = neighbours[cut ^ least] | masks[row]
            slack = neighbours[cut].bit_count() - cut.bit_count()
            assert slack >= 0
            if slack == 0 and not cut & bit[tail] and neighbours[cut] & bit[head]:
                tight_blockers.add(cut)
        assert tight_blockers
        optima[h] = tight_blockers
    left, right = optima.values()
    assert left.isdisjoint(right)
    return [[x for x in labels if min(states) & bit[x]] for states in (left, right)]


def signed_phases(marks):
    return {0, *marks, *(-h for h in marks)}


def background_guard(gadget, phases):
    remaining = {x + h for x in gadget for h in phases}
    # These primes are all 1 mod 4, so a nonresidue blocks both signs.
    q, target = 1, 0
    for p in (5, 13, 17, 29, 37, 41, 53, 61, 73, 89, 97, 101, 109, 113, 137):
        squares = {x * x % p for x in range(p)}
        residue = max(range(p), key=lambda r: sum((r - x) % p not in squares for x in remaining))
        remaining = {x for x in remaining if (residue - x) % p in squares}
        target += q * ((residue - target) * pow(q, -1, p) % p)
        q *= p
        if not remaining:
            break
    assert not remaining
    return q, target


def shifted_safe(first, second, phases):
    return all(not conflict(a, b + h) for a, b, h in product(first, second, phases))


def unscaled_replicas(count, q, gadget, phases):
    blocks = []
    for index in range(100 * count + 1):
        offset = q * index
        block = {offset + a for a in gadget}
        if all(shifted_safe(block, previous, phases) for _, previous in blocks):
            blocks.append((offset, block))
        if len(blocks) == count:
            return blocks
    raise AssertionError("Could not place the requested number of finite copies")


def forced_size(graph, marks):
    tails = {a for a, _ in marks}
    heads = {b for _, b in marks}
    assert len(tails) == len(heads) == len(marks)
    assert all(b in graph[a] for a, b in marks)
    return len(marks) + len(maximum_matching({a: bs - heads for a, bs in graph.items() if a not in tails}))


def score(graph, labels, marks, minimum):
    neighbours = set().union(*(graph[a] for a in labels))
    return sum(a not in labels and b in neighbours for a, b in marks) - len(neighbours) + len(labels) + minimum


def compare_replicas(blocks, background, optimal, marks_template):
    points = set(background)
    component = {x: 0 for x in points}
    for index, (_, block) in enumerate(blocks, 1):
        assert not points.intersection(block)
        points.update(block)
        component.update({x: index for x in block})
    assert all(not conflict(x, y) for x, y in combinations(points, 2))
    graphs = [two_layers(points, h) for h in marks_template]
    for graph in graphs:
        assert all(component[a] == component[b] for a, neighbours in graph.items() for b in neighbours)
    assert all(shifted_safe(block, background, signed_phases(marks_template)) for _, block in blocks)
    marks = [{(s + a, s + b) for s, _ in blocks} for a, b in marks_template.values()]
    size = [len(maximum_matching(graph)) for graph in graphs]
    minimum = [s - len(points) for s in size]
    count = len(blocks)
    for graph, phase_marks, match_size in zip(graphs, marks, size):
        assert match_size - forced_size(graph, phase_marks) == count

    cuts = []
    for graph, h, local_cut in zip(graphs, marks_template, optimal):
        # The guard makes the sparse background graph empty except for
        # phase 1, where the diagonal matches every background point.
        background_cut = background if h != 1 else set()
        graph_background = {a: graph[a] for a in background}
        assert len(maximum_matching(graph_background)) == (len(background) if h == 1 else 0)
        cuts.append(background_cut | {s + x for s, _ in blocks for x in local_cut})
    first, second = cuts
    defects = [count - score(g, w, f, m) for g, w, f, m in zip(graphs, (first, second), marks, minimum)]
    assert defects == [0, 0]
    assert len(first.symmetric_difference(second)) >= count
    rng = Random(20261204)
    for _ in range(160):
        sampled = set().union(*(block for _, block in blocks if rng.randrange(4) == 0))
        left = first.symmetric_difference(sampled)
        right = second
        e, f = [count - score(g, w, fs, m) for g, w, fs, m in zip(graphs, (left, right), marks, minimum)]
        assert len(left.symmetric_difference(right)) >= count - e - f
    return size


def check_uncrossing(host):
    def physical_neighbourhood(selected, right):
        return {b for b in right if any(conflict(a, b) for a in selected)}

    def slack(selected, right):
        return len(physical_neighbourhood(selected, right)) - len(selected)

    rng = Random(58849)
    labels = sorted(host)
    for _ in range(400):
        h, k = rng.sample(range(1, 9), 2)
        rh, rk = {h + x for x in host}, {k + x for x in host}
        w, v = ({x for x in labels if rng.randrange(2)} for _ in range(2))
        universe = rh | rk
        nw, nv = (physical_neighbourhood(part, universe) for part in (w, v))
        both = physical_neighbourhood(w & v, universe)
        c, p = nv - nw, (nw & nv) - both
        expected = len(c & (rh - rk)) - len(c & (rk - rh)) - len(p & rk)
        actual = slack(w | v, rh) + slack(w & v, rk) - slack(w, rh) - slack(v, rk)
        assert actual == expected


if __name__ == "__main__":
    capacities, hosts = exact_intervals(63)
    assert capacities[61] == capacities[63] == len(GADGET)
    assert all(not conflict(a, b) for a, b in combinations(GADGET, 2))
    optimal = cuts_for_gadget(GADGET, MARKS)
    q, target = background_guard(GADGET, signed_phases(MARKS))
    background = {target + q * q * a for a in hosts[37]}
    blocks = unscaled_replicas(24, q, GADGET, signed_phases(MARKS))
    sizes = compare_replicas(blocks, background, optimal, MARKS)
    assert all(not conflict(a, b) for a, b in combinations(FIBRE_GADGET, 2))
    for h, (a, b) in FIBRE_MARKS.items():
        assert 5 <= h < 10 and h % 3 == 2 and a % 9 == b % 9 == 0 and a - b > 4 * h
    fibre_opt = cuts_for_gadget(FIBRE_GADGET, FIBRE_MARKS)
    q, target = background_guard(FIBRE_GADGET, signed_phases(FIBRE_MARKS))
    fibre_background = {target + q * q * a for a in hosts[37]}
    fibre_blocks = unscaled_replicas(24, 9 * q, FIBRE_GADGET, signed_phases(FIBRE_MARKS))
    fibre_sizes = compare_replicas(fibre_blocks, fibre_background, fibre_opt, FIBRE_MARKS)
    assert {(s + x) % 9 for s, _ in fibre_blocks for edge in FIBRE_MARKS.values() for x in edge} == {0}
    check_uncrossing(hosts[61])
    print(f"Two exact phases at 61--63, {len(blocks)} unscaled replicas, matching sizes {sizes}.")
    print(f"Two nonresidue phases in one mod-9 fibre, {len(fibre_blocks)} replicas, matching sizes {fibre_sizes}.")
    print("320 perturbed cut pairs and 400 exact physical-neighbourhood uncrossing identities.")
