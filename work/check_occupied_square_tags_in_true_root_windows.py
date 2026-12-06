"""Verify actual root-footprints when the used modular tags already coincide."""

from itertools import combinations, islice, product
from math import isqrt

from check_first_square_capacity_increment import clique_search
from check_record_middle_digit_roots import capacities_from_ends, points


def square_or_equal(value):
    return isqrt(abs(value)) ** 2 == abs(value)


def legal(values):
    return all(not square_or_equal(left - right) for left, right in combinations(values, 2))


def reassemble(q, r, first, templates, cages, width):
    first_step, second_step = q ** 2, r ** 2
    second_inverse = pow(first_step, -1, second_step)
    tags = set(first)
    squares = {x * x % first_step for x in range(first_step)}
    assert all((left - right) % first_step not in squares for left, right in product(tags, repeat=2) if left != right)
    assert not any(
        all((residue - tag) % first_step not in squares and (tag - residue) % first_step not in squares for tag in tags)
        for residue in range(first_step)
    )

    all_footprints = {tag: set() for tag in tags}
    all_root_values = set()
    choices = []
    for (origin, cage_size), template in zip(cages, templates):
        physical_cage = {origin + second_step * z for z in range(cage_size)}
        assert max(physical_cage) < width
        for tag, quotient in first.items():
            projection = {(z - tag) // first_step for z in physical_cage if z % first_step == tag}
            reduced_residue = (origin - tag) * second_inverse % second_step
            assert all(z % second_step == reduced_residue for z in projection)
            direct = {a for a, y in product(quotient, projection) if square_or_equal(y - a)}
            roots = {
                signed_gap for signed_gap in range(min(projection) - max(quotient), max(projection) - min(quotient) + 1)
                if square_or_equal(signed_gap)
            }
            computed = {y - d for y, d in product(projection, roots)}.intersection(quotient)
            assert direct == computed
            assert all(a % second_step in {(reduced_residue - d) % second_step for d in roots} for a in computed)
            all_footprints[tag].update(computed)
            all_root_values.update(roots)

        phased = [
            {origin + second_step * (x + shift) for x in template
             if (origin + second_step * (x + shift)) % first_step in tags}
            for shift in range(first_step)
        ]
        assert sum(map(len, phased)) == len(template) * len(tags)
        assert all(physical_cage >= row for row in phased)
        choices.append(phased)

    full_first = [tag + first_step * x for tag, row in first.items() for x in row]
    kept_first = [
        tag + first_step * x for tag, row in first.items() for x in row
        if x not in all_footprints[tag]
    ]
    assert all(legal(kept_first + list(phase)) for phased in choices for phase in phased)
    final = kept_first + [x for phased in choices for x in max(phased, key=len)]
    assert legal(final)
    original_cross_pairs = sum(
        square_or_equal(x - y)
        for phased in choices for phase in phased for x, y in product(full_first, phase)
    )
    return (
        len(full_first), len(kept_first), [max(map(len, phased)) for phased in choices],
        all_root_values, original_cross_pairs,
    )


if __name__ == "__main__":
    adjacency, cliques, extendable = clique_search(34)
    capacities = capacities_from_ends(34, adjacency, extendable)
    assert capacities[26] == capacities[34] == 10
    second = [points(mask) for mask in islice(cliques((1 << 26) - 1, capacities[26]), 2)]
    results = []
    for length, left_origin, width in ((4, 940, 1080), (13, 5179, 5320)):
        first = dict(zip(
            (0, 3, 6),
            (points(mask) for mask in islice(cliques((1 << length) - 1, capacities[length]), 3)),
        ))
        if len(first) < 3:
            first = {tag: next(iter(first.values())) for tag in (0, 3, 6)}
        results.append(reassemble(3, 2, first, second, [(left_origin, 34), (left_origin + 2, 34)], width))

    no_roots, actual_root = results
    assert no_roots[0] == no_roots[1] and min(no_roots[2]) >= 4 and not no_roots[3] and no_roots[4] == 0
    assert 0 < actual_root[1] < actual_root[0] and min(actual_root[2]) >= 4
    assert actual_root[3] == {24 ** 2} and actual_root[4] > 0
    print("First counts before/after, second counts, normalized roots, original cross-edge incidences", results)
