"""Exhaustive finite checks for the square-shift three-layer and two-state graphs."""

import argparse
import json
from fractions import Fraction
from functools import cache
from itertools import product
from math import isqrt
from pathlib import Path


HALL_MAX_N = 12
HALL_ROOTS = (1, 2, 3, 5)
MENGER_MAX_N = 8
MENGER_ROOTS = (1, 2)
SCC_MAX_N = 55
SCC_ROOTS = (1, 2, 3)


def is_square(n):
    return n > 0 and isqrt(n) ** 2 == n


def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def submasks(mask):
    current = mask
    while True:
        yield current
        if not current:
            return
        current = (current - 1) & mask


def independent(points):
    return all(not is_square(abs(x - y)) for i, x in enumerate(points) for y in points[:i])


class SquareGraph:
    def __init__(self, n):
        self.neighbors = [
            sum(1 << j for j in range(n) if is_square(abs(i - j))) for i in range(n)
        ]

    @cache
    def capacity(self, mask):
        if not mask:
            return 0
        bit = mask & -mask
        rest = mask ^ bit
        keep = rest & ~self.neighbors[bit.bit_length() - 1]
        return max(self.capacity(rest), 1 + self.capacity(keep))

    def D(self, n):
        return self.capacity((1 << n) - 1)

    def exact_sets(self, mask):
        if not mask:
            yield 0
            return
        bit = mask & -mask
        rest = mask ^ bit
        if self.capacity(rest) == self.capacity(mask):
            yield from self.exact_sets(rest)
        keep = rest & ~self.neighbors[bit.bit_length() - 1]
        if 1 + self.capacity(keep) == self.capacity(mask):
            for subset in self.exact_sets(keep):
                yield bit | subset


def largest_matching(rows):
    owner = {}

    def augment(i, seen):
        for j in bits(rows[i]):
            if j in seen:
                continue
            seen.add(j)
            if j not in owner or augment(owner[j], seen):
                owner[j] = i
                return True
        return False

    return sum(augment(i, set()) for i in range(len(rows)))


def neighbor_union(rows):
    result = 0
    for row in rows:
        result |= row
    return result


def hall_minimum(rows):
    """Hall's deficiency formula, enumerating every subset of the formal left side."""
    n = len(rows)
    return min(
        n - subset.bit_count() + neighbor_union([rows[i] for i in bits(subset)]).bit_count()
        for subset in range(1 << n)
    )


def check_hall(graph):
    stats = dict(legal_triples=0, positive_full_bounds=0, positive_outside_bounds=0,
                 tight_positive_full=0, tight_positive_outside=0, modular_4=0,
                 modular_5=0, hall_subset_instances=0)
    first_collapsed_failure = None
    for n in range(1, HALL_MAX_N + 1):
        for am in range(1 << n):
            A = tuple(bits(am))
            if not independent(A):
                continue
            for q in HALL_ROOTS:
                t = q * q
                delta = graph.D(n + 2*t) - len(A)
                mod = 4 if q % 2 else 5 if q % 5 else None
                for bm in submasks(am):
                    B = tuple(bits(bm))
                    outer = B + tuple(b + 2*t for b in B)
                    legal = len(set(outer)) == len(outer) and independent(outer)
                    if mod and B and len({b % mod for b in B}) == 1:
                        assert legal, (n, A, B, q, mod)
                        stats[f"modular_{mod}"] += 1
                    if not legal:
                        continue
                    rows = [
                        sum(1 << a for a in A if a+t == x or is_square(abs(a+t-x)))
                        for x in outer
                    ]
                    outside = [row & ~bm for row in rows]
                    full_match = largest_matching(rows)
                    out_match = largest_matching(outside)
                    out_vertices = neighbor_union(outside).bit_count()
                    full_floor, out_floor = 2*len(B)-delta, len(B)-delta
                    assert full_match >= full_floor, (n, A, B, q)
                    assert out_vertices >= out_match >= out_floor, (n, A, B, q)
                    assert full_match == hall_minimum(rows)
                    assert out_match == hall_minimum(outside)
                    stats["hall_subset_instances"] += 2 * (1 << len(rows))
                    stats["legal_triples"] += 1
                    stats["positive_full_bounds"] += full_floor > 0
                    stats["positive_outside_bounds"] += out_floor > 0
                    stats["tight_positive_full"] += 0 < full_floor == full_match
                    stats["tight_positive_outside"] += 0 < out_floor == out_match
                    if out_floor > 0 and first_collapsed_failure is None:
                        merged = [outside[i] | outside[i+len(B)] for i in range(len(B))]
                        merged_match = largest_matching(merged)
                        if merged_match < out_floor:
                            first_collapsed_failure = dict(n=n, q=q, A=A, B=B, delta=delta,
                                                          merged_match=merged_match,
                                                          outer_match=out_match)
    stats["first_failure_after_collapsing_left_labels_in_this_range"] = first_collapsed_failure
    return stats


def directed_rows(A, t):
    return tuple(sum(1 << j for j, b in enumerate(A) if i != j and is_square(abs(a+t-b)))
                 for i, a in enumerate(A))


def disjoint_path_number(rows, starts, targets):
    """Unit vertex capacities, including starts, targets and paths with no edge."""
    n = len(rows)
    source, sink = 2*n, 2*n+1
    residual = [dict() for _ in range(2*n+2)]

    def edge(i, j, c):
        residual[i][j] = residual[i].get(j, 0) + c
        residual[j].setdefault(i, 0)

    for i, neighbors in enumerate(rows):
        edge(2*i, 2*i+1, 1)
        if starts >> i & 1:
            edge(source, 2*i, 1)
        if targets >> i & 1:
            edge(2*i+1, sink, 1)
        for j in bits(neighbors):
            edge(2*i+1, 2*j, n+1)
    flow = 0
    while True:
        parent = {source: None}
        queue = [source]
        for u in queue:
            if u == sink:
                break
            for v, capacity in residual[u].items():
                if capacity and v not in parent:
                    parent[v] = u
                    queue.append(v)
        if sink not in parent:
            return flow
        v = sink
        while v != source:
            u = parent[v]
            residual[u][v] -= 1
            residual[v][u] += 1
            v = u
        flow += 1


def direct_deletion(A, t, Y):
    minimum = len(A)
    for states in product((-1, 0, 1), repeat=len(A)):
        deleted = states.count(-1)
        if deleted >= minimum:
            continue
        final = Y + tuple(a+t*s for a, s in zip(A, states) if s >= 0)
        if len(set(final)) == len(final) and independent(final):
            minimum = deleted
    return minimum


def check_menger():
    cases = positive = zero_length = 0
    for n in range(1, MENGER_MAX_N+1):
        for am in range(1 << n):
            A = tuple(bits(am))
            if not independent(A):
                continue
            for q in MENGER_ROOTS:
                t = q*q
                rows = directed_rows(A, t)
                available = ((1 << (n+t))-1) & ~(am | am << t)
                for ym in submasks(available):
                    Y = tuple(bits(ym))
                    if not independent(Y):
                        continue
                    starts = sum(1 << i for i, a in enumerate(A) if any(is_square(abs(a-y)) for y in Y))
                    targets = sum(1 << i for i, a in enumerate(A) if any(is_square(abs(a+t-y)) for y in Y))
                    paths = disjoint_path_number(rows, starts, targets)
                    assert paths == direct_deletion(A, t, Y), (n, q, A, Y, paths)
                    cases += 1
                    positive += paths > 0
                    zero_length += bool(starts & targets)
    return dict(cases=cases, positive_deletion=positive, overlapping_terminals=zero_length)


def component_sizes(rows):
    reach = [row | (1 << i) for i, row in enumerate(rows)]
    for k in range(len(rows)):
        for i in range(len(rows)):
            if reach[i] >> k & 1:
                reach[i] |= reach[k]
    unseen = set(range(len(rows)))
    result = []
    while unseen:
        i = min(unseen)
        component = {j for j in unseen if reach[i] >> j & 1 and reach[j] >> i & 1}
        result.append(len(component))
        unseen.difference_update(component)
    return sorted(result, reverse=True)


def check_scc(graph):
    summaries = []
    for q in SCC_ROOTS:
        t = q*q
        worst = None
        per_scale = []
        for n in range(2, SCC_MAX_N+1):
            M = graph.D(n)
            if any(graph.D(n+step) > M for step in range(1, 2*t+1)):
                continue
            count = 0
            local_min = M
            local_max = 1
            for am in graph.exact_sets((1 << n)-1):
                A = tuple(bits(am))
                sizes = component_sizes(directed_rows(A,t))
                local_min = min(local_min, sizes[0])
                local_max = max(local_max, sizes[0])
                count += 1
                candidate = (Fraction(sizes[0], M), -n, A, sizes)
                if worst is None or candidate < worst:
                    worst = candidate
            row = dict(n=n, M=M, extremizers=count, min_largest_scc=local_min,
                       max_largest_scc=local_max)
            if t == 1:
                # The entire extra unit of ambient width is stable at these scales.
                residues = sorted({sum(bits(am)) % M
                                   for am in graph.exact_sets((1 << (n+1))-1)})
                gap = max(b-a for a, b in zip(residues, residues[1:]+[residues[0]+M]))
                assert gap <= local_min
                row.update(sum_residues=residues, largest_cyclic_gap=gap)
            per_scale.append(row)
        witness = None if worst is None else dict(ratio=str(worst[0]), n=-worst[1], A=worst[2],
                                                   component_sizes=worst[3])
        summaries.append(dict(q=q, plateaus=per_scale, minimum_ratio_example=witness))
    return summaries


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="Optional path for complete UTF-8 JSON results")
    args = parser.parse_args()
    max_n = max(HALL_MAX_N + 2*max(HALL_ROOTS)**2, SCC_MAX_N + 2*max(SCC_ROOTS)**2)
    graph = SquareGraph(max_n)
    # Check every capacity used for the exhaustive three-layer sweep.
    last_n = max(HALL_MAX_N+2*max(HALL_ROOTS)**2, SCC_MAX_N)
    for n in range(1,last_n+1):
        assert graph.D(n-1) <= graph.D(n) <= graph.D(n-1)+1
    assert component_sizes(directed_rows((0, 5, 15), 1)) == [3]
    assert component_sizes(directed_rows((0, 24), 25)) == [2]
    report = dict(
        domains=dict(hall_max_n=HALL_MAX_N, hall_roots=HALL_ROOTS,
                     menger_max_n=MENGER_MAX_N, menger_roots=MENGER_ROOTS,
                     scc_max_n=SCC_MAX_N, scc_roots=SCC_ROOTS,
                     scc_scale_predicate="D(N)=D(N+2q^2)"),
        hall=check_hall(graph), menger=check_menger(), scc=check_scc(graph),
        cycle_example=dict(A=[0,5,15], q=1, scc_sizes=[3]),
    )
    data = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
    if args.output is None:
        print(data, end="")
    else:
        args.output.resolve().write_text(data, encoding="utf-8")


if __name__ == "__main__":
    main()
