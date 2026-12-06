"""Check cross-prime root signatures on an exact old host and real maximal matchings."""

from collections import defaultdict

from check_complete_window_coupling_hall_deficit import maximum_matching
from check_expanded_reflection_matching import rows
from check_first_square_capacity_increment import clique_search


WIDTH = 95
HOST = (2, 5, 7, 10, 12, 15, 22, 29, 36, 42, 49, 55, 57, 60, 63, 68,
        70, 75, 81, 87, 89, 92, 94)


def verify_edge(source, target, phase, root):
    centre = WIDTH - 1 + phase
    assert centre - source - target == root**2
    assert 0 <= centre - target < WIDTH + phase
    graph = rows(HOST, centre)
    assert target in graph[HOST.index(source)]
    reduced = [[label for label in neighbors if label != target]
               for vertex, neighbors in zip(HOST, graph) if vertex != source]
    size = maximum_matching(graph)
    assert 1 + maximum_matching(reduced) == size
    return size


def verify_fixture(sources, shared, phase_pairs, root_pairs):
    assert len(set(sources + shared)) == 4
    assert len(set(sum(phase_pairs, ()))) == 4
    matches = []
    for prime, source, phases, roots in zip((5, 7), sources, phase_pairs, root_pairs):
        assert phases[0] % prime**2 == phases[1] % prime**2 and phases[0] != phases[1]
        for target, phase, root in zip(shared, phases, roots):
            assert root % prime != 0
            matches.append(verify_edge(source, target, phase, root))
    assert len(set(zip(*root_pairs))) == 2
    return matches


def all_grid_edges(prime, residue):
    modulus = prime**2
    result = defaultdict(dict)
    for phase in range(1, 63):
        if phase % modulus != residue:
            continue
        centre = WIDTH - 1 + phase
        for source in HOST:
            for root in range(1, 13):
                target = centre - source - root**2
                if root % prime and target in HOST and target != source:
                    assert target not in result[source]
                    result[source][target] = root
    return result


def verify_all_signatures(p_residue, q_residue):
    p_edges = all_grid_edges(5, p_residue)
    q_edges = all_grid_edges(7, q_residue)
    wedges = cycles = 0
    for first, first_edges in p_edges.items():
        for second, second_edges in q_edges.items():
            if first == second:
                continue
            shared = first_edges.keys() & second_edges.keys()
            signatures = {(first_edges[y], second_edges[y]) for y in shared}
            assert len(signatures) == len(shared)
            wedges += len(shared)
            cycles += len(shared) * (len(shared) - 1) // 2
    return wedges, cycles


if __name__ == "__main__":
    _, _, extendable = clique_search(WIDTH)
    assert extendable(sum(1 << point for point in HOST), len(HOST))
    assert not extendable((1 << WIDTH) - 1, len(HOST) + 1)
    distinct = verify_fixture((57, 5), (2, 7), ((1, 51), (13, 62)), ((6, 9), (10, 12)))
    repeat = verify_fixture((15, 42), (5, 55), ((7, 57), (53, 4)), ((9, 9), (10, 1)))
    signatures = [verify_all_signatures(*residues) for residues in ((1, 13), (7, 4))]
    print(f"D({WIDTH}) = {len(HOST)}; two mixed-cycle matching sizes: {distinct}, {repeat}.")
    print(f"Mixed wedge/cycle counts in the two actual residue-grid pairs: {signatures}.")
