"""Verify the finite phase moment expansion and short-resonance conditioning."""

from cmath import exp, pi
from itertools import product
from math import fsum

from check_first_square_capacity_increment import clique_search


HOST = (2, 5, 7, 10, 12, 15, 22, 29, 36, 42, 49, 55, 57, 60, 63, 68,
        70, 75, 81, 87, 89, 92, 94)


def phase(t):
    return exp(2j * pi * t)


def fejer(t, order):
    return abs(sum(phase(h * t) for h in range(order)))**2 / order**2


def direct(x, left, centre, order, modulus):
    return fsum(fejer((point - x) / modulus - centre, order) for point in left) / len(left)


def transform(x, left, centre, order, modulus):
    return {
        h: ((order - abs(h)) / order**2) * phase(-h * centre)
        * sum(phase(h * (point - x) / modulus) for point in left) / len(left)
        for h in range(1 - order, order)
    }


def check_two_set_moments():
    cases = 0
    for first_q, order, centres in product((3, 6, 11), (3, 5, 7), ((0, 0), (0.17, 0.63))):
        for step in (1, 2):
            moduli = [q**2 for q in range(first_q, 2 * first_q) if step == 1 or q % 2 == 0]
            averages = []
            tensor_terms = []
            for modulus in moduli:
                a = direct(10, HOST[:12], centres[0], order, modulus)
                b = direct(49, HOST[12:], centres[1], order, modulus)
                row = transform(10, HOST[:12], centres[0], order, modulus)
                col = transform(49, HOST[12:], centres[1], order, modulus)
                averages.append(a * b)
                tensor_terms.append(sum(u * v for u in row.values() for v in col.values()))
                assert abs(row[0] * col[0] - 1 / order**2) < 1e-13
            assert abs(fsum(averages) - sum(tensor_terms)) < 1e-12
            cases += 1
    return cases


def check_resonances():
    total = 0
    for h1, h2, limit in product(range(-6, 7), range(-6, 7), (7, 16, 31)):
        if h1 == h2 == 0:
            continue
        multiplier = abs(h2 or h1)
        variable = HOST[12:] if h2 else HOST[:12]
        other = HOST[:12] if h2 else HOST[12:]
        coord_span = 2 * limit // multiplier
        cap = max(sum(a <= b <= a + coord_span for b in variable) for a in variable)
        for fixed in other:
            pairs = ((fixed, point) if h2 else (point, fixed) for point in variable)
            active = [(y, z) for y, z in pairs if abs(h1 * (y - 10) + h2 * (z - 49)) <= limit]
            assert len(active) <= cap
            if active:
                locations = [z if h2 else y for y, z in active]
                assert max(locations) - min(locations) <= coord_span
            total += 1
    return total


if __name__ == "__main__":
    _, _, exists = clique_search(95)
    assert exists(sum(1 << point for point in HOST), len(HOST))
    assert not exists((1 << 95) - 1, len(HOST) + 1)
    print(f"D(95) = {len(HOST)}; checked {check_two_set_moments()} two-set phase moments.")
    print(f"Verified {check_resonances()} conditional short-resonance interval bounds.")
