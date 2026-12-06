"""Exact signed moments and direct small-modulus Fourier checks."""

from cmath import exp
from itertools import product
from math import comb, pi, prod, sqrt


def secant_numbers(n):
    result = [1]
    for k in range(1, n + 1):
        result.append(-sum((-1) ** (j // 2) * comb(k, j) * result[k - j]
                           for j in range(2, k + 1, 2)))
    return result


def signed_moment(a, b, j, moments):
    total = 0
    for k in range(a + 1):
        for l in range(b + 1):
            if (k + l) % 2 == 0:
                total += (comb(a, k) * comb(b, l) * (-1) ** ((k + l) // 2 + l)
                          * moments[j + a + b - k - l])
    return total


def moment_of_product(terms, moments):
    poly = [1]
    for constant, linear in terms:
        nxt = [0] * (len(poly) + 1)
        for j, value in enumerate(poly):
            nxt[j] += constant * value
            nxt[j + 1] += linear * value
        poly = nxt
    return sum(v * moments[j] for j, v in enumerate(poly))


def crt_squarefree(primes, moments):
    m = prod(primes)
    sets = [{a * a % p for a in range(1, p)} for p in primes]
    row = []
    for x in range(m):
        terms = []
        for p, sq in zip(primes, sets):
            d = x % p
            terms.append(((int(d == 0) + 2 * int(d in sq)) / sqrt(p), int(d == 0)))
        row.append(moment_of_product(terms, moments))
    row = [(v + row[-x]) / 2 for x, v in enumerate(row)]
    sq = {x * x % m for x in range(m)}
    assert all(abs(v) < 1e-12 or x in sq or (-x) % m in sq for x, v in enumerate(row))
    eig = [sum(v * exp(2j * pi * j * x / m) for x, v in enumerate(row)) for j in range(m)]
    assert min(z.real for z in eig) > -1e-8 and max(abs(z.imag) for z in eig) < 1e-8
    denominator = moment_of_product([(sqrt(p), 1) for p in primes], moments)
    assert abs(eig[0] - denominator) < 1e-8
    return m * row[0] / denominator


def prime_depths(axes, moments):
    local = []
    for p, h in axes:
        options = [[(sqrt(p), 1)] * h]
        for j in range(h):
            for sign in (1, -1):
                options.append([(1 / sqrt(p), 1)] * j + [(sqrt(p), 1)] * (h - 1 - j)
                               + [(sign * 1j, 1)])
        local.append(options)
    evaluations = [moment_of_product([x for f in freqs for x in f], moments).real
                   for freqs in product(*local)]
    assert min(evaluations) > -1e-8
    return len(evaluations)


if __name__ == "__main__":
    e = secant_numbers(25)
    assert e[:9] == [1, 0, 1, 0, 5, 0, 61, 0, 1385]
    triples = [(a, b, j) for a in range(26) for b in range(26 - a)
               for j in range(26 - a - b)]
    assert all(signed_moment(a, b, j, e) >= 0 for a, b, j in triples)
    print(f"{len(triples)} exact nonnegative mixed integer moments through total degree 25.")
    for primes in ((3, 7), (3, 7, 11)):
        print(f"Modulus {prod(primes)}: all true support and DFT checks pass; bound {crt_squarefree(primes, e):.9f}.")
    tests = [((3, 1), (7, 2), (11, 2)), ((3, 3), (7, 2), (11, 2), (19, 1))]
    print(f"{sum(prime_depths(a, e) for a in tests)} multiple-depth spectral sign and depth patterns pass.")
