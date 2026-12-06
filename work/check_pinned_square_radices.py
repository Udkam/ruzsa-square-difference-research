"""Finite checks for pinned square radices, including overlapping factors."""

from itertools import combinations, product
from math import log, pi, sqrt, tan

from check_mean_square_modular_capacity import capacity


def check_square_slices():
    tests = 0
    for b, j in product(range(1, 13), repeat=2):
        m = (b * j) ** 2
        upper = {i * i % m for i in range(m)}
        lower = {i * i % (j * j) for i in range(j * j)}
        for d in range(j * j):
            assert (b * b * d in upper) == (d in lower)
            tests += 1

    capacities = {q: capacity(q * q) for q in range(1, 10)}
    for q, value in capacities.items():
        for j in range(1, q + 1):
            if q % j == 0:
                assert value <= (q // j) ** 2 * capacities[j]
    return tests, capacities


def log_row(p, angle):
    t = tan(angle)
    return log((1 + sqrt(p) * t) / (1 + t / sqrt(p)))


def check_shared_angles():
    primes = (3, 7, 11, 19, 23)
    exponents = (3, 6, 0, 2, 0)
    old_angles = (pi / 4, pi / 6, 0, pi / 12, 0)
    cases = 0
    for tau in (0.01, 0.1, 0.25):
        for size in range(len(primes) + 1):
            for cofactor in combinations(primes, size):
                new_angles = [
                    min(pi / 4, (1 - tau) * angle + (tau / size if p in cofactor else 0))
                    for p, angle in zip(primes, old_angles)
                ]
                assert sum(new_angles) <= pi / 2 + 1e-12
                assert max(new_angles) <= pi / 4
                old_log = sum(e * log_row(p, a) for p, a, e in
                              zip(primes, old_angles, exponents))
                lower = old_log + sum(exponents) * pi / 2 * log(1 - tau)
                lower += sum(log(sqrt(p) * tau / size) for p in cofactor)
                actual = sum((e + (p in cofactor)) * log_row(p, a)
                             for p, a, e in zip(primes, new_angles, exponents))
                assert actual >= lower - 1e-12
                cases += 1
    return cases


def check_deep_odd_endpoint():
    checks = 0
    for p, tau in product((3, 7, 19, 103, 991, 10007), (0.01, 0.1, 0.25)):
        xi = tau / sqrt(p)
        angle = pi / 2 - xi
        ratio = (tan(xi) + 1 / sqrt(p)) / (1 + tan(xi) / sqrt(p))
        assert abs(log(ratio) - log(sqrt(p)) + log_row(p, angle)) < 1e-11
        assert ratio <= (1 + 2 * tau) / sqrt(p)
        checks += 1
    return checks


def check_dyadic_endpoint():
    s = sqrt(2)
    r_star = (1 - s + sqrt((s - 1) ** 2 + 8 * s)) / 2
    prev = 0
    for tau in (0.25, 0.1, 0.01, 0.001, 0.0001):
        coefficient = (1 + tan(tau)) / s
        u = 2 / (1 + coefficient + sqrt((1 + coefficient) ** 2 + 4 * coefficient))
        assert abs(u + coefficient * u * (1 + u) - 1) < 1e-12
        assert u < tan(pi / 2 - tau)
        assert prev < 1 + u < r_star
        prev = 1 + u
    return log(r_star / s, 2)


if __name__ == "__main__":
    cases, caps = check_square_slices()
    print(f"{cases} direct lifted square decisions, b,j=1..12; capacities for roots 1..9: {caps}")
    print(f"{check_shared_angles()} sector allocations checked including repeated primes across the factors.")
    print(f"{check_deep_odd_endpoint()} near-endpoint odd prime checks.")
    print(f"Dyadic endpoint, c2={check_dyadic_endpoint():.12f}.")
