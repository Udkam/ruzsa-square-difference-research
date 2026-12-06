"""Finite Fourier and actual-host checks for variable square-depth sector kernels."""

from itertools import product
from math import atan, ceil, pi, prod, sqrt

import numpy as np

from check_stable_thin_wing_square_cuts import exact_intervals


def angle(prime, coefficient):
    if prime == 2:
        return 3 * pi / 8
    if prime % 4 == 1:
        return 0.0
    return atan((prime - coefficient) / (sqrt(prime) * (coefficient - 1)))


def local_weight(difference, prime, depth, coefficient):
    if depth == 0:
        return 1.0
    weight = 1.0
    for layer in range(depth):
        if difference % prime:
            if prime == 2:
                unit_guard = 4 if layer == depth - 1 else 8
                return weight * unit_guard * (1 - 1 / sqrt(2)) if difference % unit_guard == 1 else 0.0
            if pow(difference % prime, (prime - 1) // 2, prime) != 1:
                return 0.0
            return weight * 2 * (prime - coefficient) / (prime - 1)
        if difference % (prime ** 2):
            return 0.0
        difference //= prime ** 2
        weight *= prime * coefficient
    return weight


def check_fourier_increments():
    cases = frequencies = preserved = 0
    for p, max_depth in ((2, 6), (3, 3), (5, 2), (7, 2), (11, 2), (13, 2)):
        coefficients = (sqrt(p), p ** 0.65) if p % 4 == 3 else (sqrt(p),)
        for c in coefficients:
            old, bound = np.ones(1), angle(p, c)
            for e in range(1, max_depth + 1):
                modulus = p ** (2 * e)
                data = np.array([local_weight(d, p, e, c) for d in range(modulus)])
                squares = {r * r % modulus for r in range(modulus)}
                assert all((value > 0) == (d in squares) for d, value in enumerate(data))
                assert np.allclose(data.reshape(p * p, len(old)).mean(axis=0), old)
                for coefficients_array in (data, data - np.tile(old, p * p)):
                    spectrum = np.fft.fft(coefficients_array) / modulus
                    for sign in (1, -1):
                        rotated = np.exp(sign * 1j * (pi / 2 - bound)) * spectrum
                        assert np.min(rotated.real) > -1e-10
                    frequencies += len(spectrum)
                increment = np.fft.fft(data - np.tile(old, p * p)) / modulus
                assert np.max(np.abs(increment[::p * p])) < 1e-10
                preserved += len(old)
                old = data
                cases += 1
    return cases, frequencies, preserved


def square_at_exponent(difference, prime, exponent):
    depth = 0
    while depth < exponent and difference % prime == 0:
        depth += 1
        difference //= prime
    if depth == exponent:
        return True
    if depth % 2:
        return False
    if prime == 2:
        return difference % (2 ** min(3, exponent - depth)) == 1
    return pow(difference % prime, (prime - 1) // 2, prime) == 1


def positive_sector(matrix, bound):
    diagonal_scale = max(1.0, np.max(np.abs(np.diag(matrix))))
    for sign in (1, -1):
        rotated = np.exp(sign * 1j * (pi / 2 - bound)) * matrix / diagonal_scale
        hermitian = (rotated + rotated.conj().T) / 2
        assert np.linalg.eigvalsh(hermitian)[0] > -1e-9


def check_variable_actual_hosts(hosts):
    hosts_checked = ordered_pairs = physical_modes = 0
    for width in range(23, len(hosts)):
        points = sorted(hosts[width])
        for scenario in ("one odd", "two odd", "two small", "variable binary"):
            parameters = {p: sqrt(p) for p in (3, 5, 7, 11, 13, 17)}
            if scenario == "two odd":
                parameters.update({1019: 1019 ** 0.8, 1031: 1031 ** 0.8})
            if scenario == "variable binary":
                parameters[2] = sqrt(2)
            depths = []
            for i, x in enumerate(points):
                choices = (2, 3, 7, 11) if scenario == "variable binary" else (3, 7, 11)
                p = choices[i % len(choices)]
                row = {p: 1 + (i + x) % 4, 5: 1 + i % 3}
                if i % 2 == 0:
                    row[13] = 1 + x % 3
                if i % 4 == 0:
                    row[17] = 1
                if scenario == "two odd" and i % 3:
                    row[1019 if i % 2 else 1031] = 1
                if scenario == "two small" and i % 2:
                    row[(3, 7, 11)[(i + 1) % 3]] = 1 + x % 3
                depths.append(row)
            budget = max(sum(angle(p, parameters[p]) for p in row) for row in depths)
            matrix = np.ones((len(points), len(points)))
            for p, c in parameters.items():
                local = np.array([
                    [local_weight(y - x, p, ceil(min(depths[i].get(p, 0), depths[j].get(p, 0)) / 2), c)
                     for j, y in enumerate(points)] for i, x in enumerate(points)
                ])
                positive_sector(local - 1, angle(p, c))
                matrix *= local
            positive_sector(matrix - 1, budget)
            for i, j in product(range(len(points)), repeat=2):
                if matrix[i, j] > 0:
                    for p in depths[i].keys() & depths[j].keys():
                        e = min(depths[i][p], depths[j][p])
                        assert square_at_exponent(points[j] - points[i], p, e)
                ordered_pairs += 1
            physical_shape = (1 - 2 * budget / pi) / 2
            frequencies = (0,) if scenario == "two small" else (-3, -0.5, 0, 0.5, 3)
            for frequency in frequencies:
                h = (1 - 2j * frequency) ** (-physical_shape)
                modes = np.exp(-2j * pi * frequency * np.array(points) / width) / len(points)
                energy = np.vdot(modes, h * matrix @ modes).real
                assert energy + 1e-7 >= h.real * abs(sum(modes)) ** 2
                physical_modes += 1
            hosts_checked += 1
    return hosts_checked, ordered_pairs, physical_modes


def check_same_row_completion():
    cases = nonzero = 0
    for factors in ({3: 1}, {3: 3, 5: 1}, {7: 2, 13: 3}, {3: 1, 5: 1, 17: 2}, {2: 3, 5: 1}):
        modulus = prod(p ** e for p, e in factors.items())
        completion = prod(p ** (2 * ceil(e / 2)) for p, e in factors.items())
        for quotient in range(-200, 201):
            difference = modulus * quotient
            weight = prod(local_weight(difference, p, ceil(e / 2), sqrt(p))
                          for p, e in factors.items())
            assert (weight > 0) == (difference % completion == 0)
            nonzero += weight > 0
            cases += 1
    return cases, nonzero


if __name__ == "__main__":
    _, exact_hosts = exact_intervals(57)
    print("cyclic depths, Fourier frequency tests, unchanged conductors", check_fourier_increments())
    print("true-host assignments, directed support tests, physical modes", check_variable_actual_hosts(exact_hosts))
    print("same-row multiples, nonzero kernels", check_same_row_completion())
