"""Check aligned and nonaligned zero-sum cycles on exact integer hosts."""

from check_canonical_extremizers_and_jump_prices import mask
from check_first_square_capacity_increment import clique_search
from check_simultaneous_shifted_reflection_cycles import saturating_matching


def fixture(width, host, cycle, phases, roots, physical_edges):
    _, _, exists = clique_search(width)
    assert exists(mask(host), len(host))
    assert not exists((1 << width) - 1, len(host) + 1)
    assert len(set(cycle)) == len(set(phases)) == 4
    assert set(cycle).issubset(host)
    sizes = []
    for index, (phase, root, physical) in enumerate(zip(phases, roots, physical_edges)):
        center = width - 1 + phase
        left, right = physical
        original_pair = {left, center - right}
        assert original_pair == {cycle[index], cycle[(index + 1) % 4]}
        assert right - left == root * root
        reflected = tuple(center - a for a in host if 0 <= center - a < width)
        matching = saturating_matching(host, reflected, physical)
        assert matching[left] == right
        sizes.append(len(matching))

    start = roots.index(min(roots))
    r = roots[start:] + roots[:start]
    t = phases[start:] + phases[:start]
    x = cycle[start:] + cycle[:start]
    p, q = r[1] - r[0], r[3] - r[0]
    imbalance = r[2] - r[0] - p - q
    signed_squares = r[0] ** 2 - r[1] ** 2 + r[2] ** 2 - r[3] ** 2
    assert signed_squares == t[0] - t[1] + t[2] - t[3] == 0
    assert signed_squares == 2 * p * q + imbalance * (r[2] + r[0] + p + q)
    assert x[2] - x[0] == t[1] - t[0] - (2 * r[0] + p) * p
    assert x[3] - x[1] == t[3] - t[0] - (2 * r[0] + q) * q
    diagonal_lengths = (abs(x[2] - x[0]), abs(x[3] - x[1]))
    return len(host), sizes, tuple(sorted(diagonal_lengths)), imbalance


if __name__ == "__main__":
    host31 = (0, 2, 5, 7, 10, 12, 15, 17, 20, 22)
    aligned = fixture(31, host31, (7, 10, 15, 12), (3, 4, 6, 5), (4, 3, 3, 4),
                      ((7, 23), (10, 19), (15, 24), (12, 28)))
    assert aligned[2:] == ((2, 8), 0)
    print("Aligned zero sum (capacity, matching sizes, diagonals, root imbalance):", aligned, flush=True)

    host95 = (2, 5, 7, 10, 12, 15, 22, 29, 36, 42, 49, 55, 57, 60, 63, 68, 70, 75, 81, 87, 89, 92, 94)
    nonaligned = fixture(95, host95, (5, 10, 36, 57), (2, 1, 3, 4), (9, 7, 2, 6),
                         ((5, 86), (10, 59), (36, 40), (57, 93)))
    assert nonaligned[2:] == ((31, 47), -2)
    print("Nonaligned zero sum (capacity, matching sizes, diagonals, root imbalance):", nonaligned)
