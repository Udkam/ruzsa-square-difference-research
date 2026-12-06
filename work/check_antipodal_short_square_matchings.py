"""Check antipodal square conflicts on an unedited exact plateau host."""

from math import isqrt

from check_first_square_capacity_increment import clique_search
from check_record_middle_digit_roots import capacities_from_ends, square_edges
from check_stable_thin_wing_square_cuts import maximum_matching


A = (0, 5, 10, 13, 15, 20, 27, 32, 34, 37, 39, 42, 44, 47)
CYCLE = ((20, 27), (27, 0), (0, 47), (47, 20))


def square_root(value):
    root = isqrt(value)
    return root if root * root == value else None


def edges(shift, include_collisions):
    result = {}
    for x in A:
        result[x] = set()
        for y in A:
            root = square_root(abs(y + shift - x))
            if root is not None and (root or include_collisions):
                result[x].add(y)
    return result


def check_host():
    adjacency, _, extendable = clique_search(80)
    capacities = capacities_from_ends(80, adjacency, extendable)
    assert len(A) == capacities[48] == capacities[50] == 14
    assert not square_edges(A)

    assert tuple(square_root(abs(y + 2 - x)) for x, y in CYCLE) == (3, 5, 7, 5)
    cycle_sources = {x for x, _ in CYCLE}
    cycle_targets = {y for _, y in CYCLE}
    collision_edges = {(x, y) for x in A for y in A if x == y + 2}
    assert len(collision_edges) == 4
    for include_collisions, size in ((False, 10), (True, 14)):
        graph = edges(2, include_collisions)
        assert len(maximum_matching(graph)) == size
        remaining = {x: neighbors - cycle_targets for x, neighbors in graph.items()
                     if x not in cycle_sources}
        extension = CYCLE + tuple(maximum_matching(remaining))
        assert len(extension) == size
        if include_collisions:
            assert collision_edges <= set(extension)

    shifts = (2, 8, 18, 32)
    deficits = sum(capacities[48 + shift] - len(A) for shift in shifts)
    long_incidence = dict.fromkeys(A, 0)
    forbidden_incidence = dict.fromkeys(A, 0)
    total_positive = 0
    for shift in shifts:
        graph = edges(shift, True)
        matching = maximum_matching(graph)
        assert len(matching) >= 2 * len(A) - capacities[48 + shift]
        collision_labels = [v for x, y in matching if x == y + shift for v in (x, y)]
        assert len(collision_labels) == len(set(collision_labels))
        total_positive += sum(x != y + shift for x, y in matching)
        for x, y in matching:
            if x != y + shift and abs(x - y) > 5:
                long_incidence[x] += 1
                long_incidence[y] += 1
        for x, neighbors in graph.items():
            for y in neighbors:
                if x != y + shift and abs(x - y) <= 5:
                    forbidden_incidence[x] += 1
                    forbidden_incidence[y] += 1
    assert sum(max(0, len(shifts) - forbidden_incidence[x] - long_incidence[x])
               for x in A) <= 2 * deficits
    print("D(48)=D(50)=14. Three-root cycle extends to matching sizes 10 and 14.")
    print(f"Four shifts: {total_positive} matched positive arcs,"
          f" {sum(long_incidence.values()) // 2} with old-label distance > 5.")


def divisor_count(value):
    return sum(1 if divisor * divisor == value else 2
               for divisor in range(1, isqrt(value) + 1) if value % divisor == 0)


def check_norm_count():
    height = 20_000
    max_s = isqrt(height // 2)
    largest_count = 0
    for distance in range(1, 2049):
        divisor_bound = divisor_count(distance)
        real_band_count = (2 * isqrt(height + distance)).bit_length()
        for sign in (-1, 1):
            real_count = 0
            for s in range(1, max_s + 1):
                value = 2 * s * s + sign * distance
                if value > 0 and square_root(value):
                    real_count += 1
            assert real_count <= divisor_bound * real_band_count
            largest_count = max(largest_count, real_count)
        imaginary_count = sum(bool(square_root(distance - 2 * s * s))
                              for s in range(1, min(max_s, isqrt(distance // 2)) + 1))
        assert imaginary_count <= divisor_bound
    print(f"Norm counts checked for d<=2048 and h<=20000. Max real count {largest_count}.")


if __name__ == "__main__":
    check_host()
    check_norm_count()
