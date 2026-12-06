"""Exact rational tests for predictions in disjunctive square-graph maps."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import isqrt, prod
from random import Random

from check_mixed_modular_occupancy import squarefree_part
from check_stable_thin_wing_square_cuts import exact_intervals


def square_edge(a, b):
    distance = abs(a - b)
    return distance > 0 and isqrt(distance) ** 2 == distance


def fractional_colours(width, seed):
    if width == 2:
        return 2, [{0}, {1}]
    colours = [{x + shift for x in seed if 0 <= x + shift < width}
               for shift in range(1 - width, width)]
    kappa = Fraction(len(colours), len(seed))
    for value in range(width):
        assert Fraction(sum(value in colour for colour in colours), len(colours)) == 1 / kappa
    assert all(not square_edge(a, b) for colour in colours for a, b in combinations(colour, 2))
    return kappa, colours


def make_chart(width, alphabet, rng):
    points = [x for x in range(width) if rng.randrange(5)]
    labels = {}
    for x in points:
        forbidden = {labels[y] for y in labels if square_edge(x, y)}
        labels[x] = next(c for c in range(len(forbidden) + 1) if c not in forbidden)
    digits = max(1, max(labels.values()).bit_length()) + 2
    image = {}
    for x, colour in labels.items():
        image[x] = tuple(
            1 if (colour >> i) & 1 else 2 * rng.randrange(2) if alphabet >= 3 else 0
            for i in range(digits)
        )
    assert all(any(square_edge(a, b) for a, b in zip(image[x], image[y]))
               for x, y in combinations(points, 2) if square_edge(x, y))
    return image, digits


def verify_window_moment(image, capacity, kappa, windows, weights, predictions, variables):
    actual = Fraction(0)
    budget = Fraction(0)
    for (start, step, length), weight, word in zip(windows, weights, predictions):
        for j in range(length):
            x = start + step * j
            if x in image:
                actual += weight * prod(
                    z for z, a, b in zip(variables, image[x], word) if a != b
                )
        budget += weight * capacity[length]
    bound = budget * prod(1 + (kappa - 1) * z for z in variables)
    assert actual <= bound
    return actual, bound


def verify_periodic_chart(image, digits, width, period, capacity, kappa):
    square_period = period * squarefree_part(period)
    window_length = (width + square_period - 1) // square_period
    guess = {}
    for residue in range(period):
        words = [image[x] for x in image if x % period == residue]
        guess[residue] = tuple(
            Counter(word[i] for word in words).most_common(1)[0][0]
            for i in range(digits)
        ) if words else (0,) * digits
    exact_budget = sum(capacity[1 + (width - 1 - r) // square_period]
                       for r in range(min(width, square_period)))
    assert exact_budget <= square_period * capacity[window_length]
    for j in range(digits + 1):
        retained = [x for x in image if image[x][:j] == guess[x % period][:j]]
        assert len(retained) <= exact_budget * kappa ** (digits - j)
        matching = sum(sum(a == b for a, b in zip(image[x], guess[x % period])) >= j
                       for x in image)
        assert matching <= exact_budget * 2 ** digits * kappa ** (digits - j)
    return digits + 1


if __name__ == "__main__":
    capacity, hosts = exact_intervals(67)
    rng = Random(462719)
    moment_count = period_count = 0
    for alphabet, width, _ in product((2, 3, 5, 7, 11), (9, 17, 31, 48, 67), range(3)):
        kappa, _ = fractional_colours(alphabet, hosts[alphabet])
        image, digits = make_chart(width, alphabet, rng)
        windows = [(rng.randrange(-5, width), rng.choice((1, 4, 9, 16)), rng.randrange(1, 15))
                   for _ in range(12)]
        weights = [Fraction(rng.randrange(5), rng.randrange(1, 7)) for _ in windows]
        guesses = [rng.choice(tuple(image.values())) for _ in windows]
        for _ in range(10):
            variables = [rng.choice((Fraction(0), Fraction(1, 7), Fraction(2, 3), Fraction(1)))
                         for _ in range(digits)]
            verify_window_moment(image, capacity, kappa, windows, weights, guesses, variables)
            moment_count += 1
        for p in (1, 2, 3, 4, 6, 9, 12):
            period_count += verify_periodic_chart(image, digits, width, p, capacity, kappa)
    for z in (Fraction(0), Fraction(1, 7), Fraction(2, 3), Fraction(1)):
        actual, bound = verify_window_moment(
            {0: (0,), 1: (1,)}, capacity, 2, [(0, 1, 2)], [Fraction(1)], [(0,)], [z]
        )
        assert actual == bound
    print(f"{moment_count} weighted window moment checks and {period_count} periodic predictor thresholds")
    print("Four exact equality checks on the actual two-point square window.")
