"""Finite exact-template checks for grid-rounded root graphs and several masks."""

from fractions import Fraction
from itertools import combinations, islice, product
from math import gcd, isqrt
from random import Random

from check_first_square_capacity_increment import clique_search
from check_record_middle_digit_roots import capacities_from_ends, points


def square(value):
    return isqrt(value) ** 2 == value


def candidate_roots(gap, width):
    return tuple(range(isqrt(gap - width) + 1, isqrt(gap + width - 1) + 1))


def quotient_color(addresses, template):
    uncoloured = set(addresses)
    colors = {}
    colour = 0
    while uncoloured:
        origin = max(
            range(min(uncoloured) - max(template), max(uncoloured) + 1),
            key=lambda offset: sum(offset + value in uncoloured for value in template),
        )
        covered = uncoloured.intersection(origin + value for value in template)
        assert covered
        for value in covered:
            colors[value] = colour
        uncoloured.difference_update(covered)
        colour += 1
    return colors


def root_calendar(starts, width, active):
    phases = {}
    grid_addresses = {}
    margins = {}
    for i, j, modulus in active:
        for index in (i, j):
            position = starts[index] - modulus ** 2 // 2
            address, remainder = divmod(position, modulus ** 2)
            assert width < remainder < modulus ** 2 - width
            grid_addresses[index, modulus] = address
            phases[index, modulus] = modulus ** 2 * address % (2 * modulus)
        difference = grid_addresses[j, modulus] - grid_addresses[i, modulus]
        assert difference > 0 and square(difference)
        center = modulus * isqrt(difference)
        assert (phases[j, modulus] - phases[i, modulus] - center ** 2) % (2 * modulus) == 0
        gap = starts[j] - starts[i]
        assert abs(center ** 2 - gap) < width
        actual = candidate_roots(gap, width)
        assert actual
        margins[modulus] = max(margins.get(modulus, 0), max((root - center) ** 2 for root in actual))
    return phases, grid_addresses, margins


def one_palette(templates, high_template, count, width):
    modulus = next(
        value for value in range(width + 7, 5000)
        if all(
            isqrt(value ** 2 * gap + width + 6) == isqrt(value ** 2 * gap - width - 7)
            for gap in range(1, count) if not square(gap)
        )
    )
    starts = [modulus ** 2 * index + index % 7 for index in range(count)]
    active = [(i, j, modulus) for i, j in combinations(range(count), 2) if square(j - i)]
    inactive = set(combinations(range(count), 2)) - {(i, j) for i, j, _ in active}
    assert all(not candidate_roots(starts[j] - starts[i], width) for i, j in inactive)
    phases, addresses, margins = root_calendar(starts, width, active)
    assert margins[modulus] == 0
    assignment = quotient_color(addresses.values(), high_template)
    degree = max(sum(index in (i, j) for i, j, _ in active) for index in range(count))
    palette = max(assignment.values()) + 1
    assert palette < degree
    for i, j, _ in active:
        assert assignment[addresses[i, modulus]] != assignment[addresses[j, modulus]]

    random = Random(20261205)
    for _ in range(200):
        colors = [random.randrange(palette) for _ in range(2 * modulus)]
        survivors = [
            [starts[index] + coord for coord in templates[index % len(templates)]
             if colors[(starts[index] + coord - phases[index, modulus]) % (2 * modulus)]
             == assignment[addresses[index, modulus]]]
            for index in range(count)
        ]
        if min(map(len, survivors)) >= 2:
            break
    else:
        raise AssertionError("No one-palette mask kept two points per slab")
    assert all(not square(y - x) for i, j in combinations(range(count), 2)
               for x, y in product(survivors[i], survivors[j]))
    return modulus, len(active), degree, palette, sum(map(len, survivors))


def multiple_palettes(templates, width):
    starts = [0, 20 ** 2, 29 ** 2]
    active = [(0, 1, 20), (1, 2, 21), (0, 2, 29)]
    assert gcd(20, 21, 29) == 1
    phases, addresses, margins = root_calendar(starts, width, active)
    assert set(margins.values()) == {1}
    random = Random(20261205)
    for _ in range(2000):
        kept = [[start + x for x in template] for start, template in zip(starts, templates)]
        for i, j, modulus in active:
            circumference = 2 * modulus
            length = Fraction(circumference, 4)
            starts_of_bins = [
                length * index + Fraction(random.randint(-12, 12), 48) * length for index in range(4)
            ]
            colors = [random.randrange(2) for _ in starts_of_bins]
            for vertex in (i, j):
                required = addresses[vertex, modulus] % 2
                updated = []
                for point in kept[vertex]:
                    phase = (point - phases[vertex, modulus] - starts_of_bins[0]) % circumference + starts_of_bins[0]
                    for index, lower in enumerate(starts_of_bins):
                        upper = starts_of_bins[index + 1] if index < 3 else starts_of_bins[0] + circumference
                        if colors[index] == required and lower + 1 < phase < upper - 1:
                            updated.append(point)
                kept[vertex] = updated
        if min(map(len, kept)) >= 3:
            break
    else:
        raise AssertionError("No multiple-palette mask kept three points per slab")
    assert all(not square(y - x) for i, j in combinations(range(3), 2) for x, y in product(kept[i], kept[j]))
    return list(map(len, kept))


if __name__ == "__main__":
    width, count = 73, 60
    adjacency, cliques, extendable = clique_search(width)
    capacities = capacities_from_ends(width, adjacency, extendable)
    exact = [points(mask) for mask in islice(cliques((1 << width) - 1, capacities[width]), 3)]
    high = points(next(cliques((1 << count) - 1, capacities[count])))
    print("Common modulus; true active edges; degree; colors; retained points", one_palette(exact, high, count, width))
    print("Retained in three exact slabs with three different centre moduli", multiple_palettes(exact, width))
