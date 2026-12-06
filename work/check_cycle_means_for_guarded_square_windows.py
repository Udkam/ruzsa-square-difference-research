"""Verify the guarded block-cycle fixture and the square-grid calibration."""

from math import isqrt

from check_antipodal_short_square_matchings import A, edges, square_root
from check_first_square_capacity_increment import clique_search
from check_stable_thin_wing_square_cuts import maximum_matching


def visible_roots(distance, width, shift):
    lower = distance - (width - 1) - shift
    upper = distance + (width - 1) + shift
    assert lower > 0
    return tuple(range(isqrt(lower - 1) + 1, isqrt(upper) + 1))


def window_start(label, width):
    return label - label % width


def check_guarded_exact_cycle():
    _, _, extendable = clique_search(50)
    assert extendable((1 << 48) - 1, 14)
    assert not extendable((1 << 50) - 1, 15)
    assert len(A) == 14
    assert all(square_root(y - x) is None for x in A for y in A if y > x)

    width, shift = 3, 2
    cycle = (0, 47, 20, 27)
    arcs = tuple(zip(cycle, cycle[1:] + cycle[:1]))
    starts = tuple(window_start(x, width) for x in cycle)
    assert starts == (0, 45, 18, 27)
    occupied_labels = {x for x in A if window_start(x, width) in starts}
    assert occupied_labels == set(cycle)
    deviations = []
    roots = []
    for x, y in arcs:
        start_difference = window_start(y, width) - window_start(x, width)
        signed_square = y + shift - x
        root = square_root(abs(signed_square))
        assert root and visible_roots(abs(start_difference), width, shift) == (root,)
        roots.append(root)
        deviations.append(signed_square - start_difference)
    assert roots == [7, 5, 3, 5]
    assert deviations == [4, 2, 0, 2]
    assert sum(deviations) == shift * len(arcs)

    for include_collisions, size in ((False, 10), (True, 14)):
        graph = edges(shift, include_collisions)
        assert len(maximum_matching(graph)) == size
        remainder = {x: adjacent - occupied_labels for x, adjacent in graph.items()
                     if x not in occupied_labels}
        matching = arcs + tuple(maximum_matching(remainder))
        assert len(matching) == size
        delta = len(A) - size
        residual = sum(y % width - x % width for x, y in matching)
        assert abs(residual) <= delta * (width - 1)
    print("Exact plateau D(48)=D(50)=14, four individually guarded pairs.")
    print("Cycle deviations (4,2,0,2), mean 2, matching extensions of size 10 and 14.")


def check_grid_calibration():
    for q in (5, 10):
        width = q * q
        shift = 2 * (3 * q // 5) ** 2
        assert shift == 18 * width // 25
        u, v = 2 * q, 2 * q + 1
        indices = (0, u * u, u * u + v * v, v * v)
        cycle = tuple(zip(indices, indices[1:] + indices[:1]))
        for i, j in cycle:
            displacement = (j - i) * width
            root = q * isqrt(abs(j - i))
            assert visible_roots(abs(displacement), width, shift) == (root,)
            permitted_conflicts = []
            for a in range(width):
                for b in range(width):
                    if square_root(abs(displacement + b + shift - a)):
                        permitted_conflicts.append((a, b))
            assert permitted_conflicts == [(a, a - shift) for a in range(shift, width)]
            assert len(permitted_conflicts) == 7 * width // 25
    print("Square-grid four-cycles: q=5 and 10, every permitted arc drops by h.")


if __name__ == "__main__":
    check_guarded_exact_cycle()
    check_grid_calibration()
