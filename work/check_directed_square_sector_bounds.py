"""Finite checks for the sector estimates. Uses only the standard library."""

from cmath import exp, phase
from fractions import Fraction
from itertools import product
from math import atan, ceil, isqrt, pi, prod, sqrt, tan


def close(a, b):
    assert abs(a - b) < 1e-8 * max(1, abs(b)), (a, b)


def odd_kernel(p, h, angle):
    words = list(product(range(p), repeat=h))
    squares = {a * a % p for a in range(1, p)}
    masses = [0.0] * h
    total = 1.0
    for j in reversed(range(h)):
        masses[j] = total * (p - 1) * tan(angle) / (sqrt(p) + tan(angle))
        total += masses[j]
    table = {}
    for x in words:
        j = next((i for i, a in enumerate(x) if a), h)
        if j == h:
            table[x] = 1.0
        elif x[j] in squares:
            table[x] = masses[j] / (len(squares) * p ** (h - j - 1))
    spectrum = [
        sum(value * exp(2j * pi * sum(a * b for a, b in zip(k, x)) / p)
            for x, value in table.items())
        for k in words
    ]
    close(spectrum[0], ((1 + sqrt(p) * tan(angle)) /
                        (1 + tan(angle) / sqrt(p))) ** h)
    for k, lam in zip(words[1:], spectrum[1:]):
        j = max(i for i, a in enumerate(k) if a)
        close(lam.real, 1 + sum(masses[j + 1:]) - masses[j] / (p - 1))
        close(abs(lam.imag), masses[j] * sqrt(p) / (p - 1))
        close(abs(phase(lam)), angle)
    physical_tables = 0
    for depth in (2 * h - 1, 2 * h):
        modulus = p ** depth
        squares_mod = {a * a % modulus for a in range(modulus)}
        # Odd-position digits cancel exactly when the two endpoints agree there.
        physical = [sum(a * p ** (2 * i) for i, a in enumerate(x)) for x in words]
        for x, a in zip(words, physical):
            for y, b in zip(words, physical):
                delta = tuple((v - u) % p for u, v in zip(x, y))
                assert (delta in table) == ((b - a) % modulus in squares_mod)
        physical_tables += len(words) ** 2
    return spectrum, physical_tables


def binary_kernel(e, angle):
    modulus = 4 ** e
    # Strictly below the allowed bounds or at the exact baseline angle.
    u = sqrt(2) - 1 if abs(angle - 3 * pi / 8) < 1e-8 else 0.15
    assert u <= tan(angle)
    assert u + (1 + 1 / tan(angle)) * u * (1 + u) / sqrt(2) <= 1 + 1e-13
    table = {0: 1.0}
    for j in range(1, e + 1):
        shell = {4 ** (e - j) * (v * v % (4 ** j)) for v in range(1, 4 ** j, 2)}
        for x in shell:
            table[x] = u * (1 + u) ** (j - 1) / len(shell)
    assert set(table) == {a * a % modulus for a in range(modulus)}
    spectrum = [sum(c * exp(2j * pi * k * x / modulus) for x, c in table.items())
                for k in range(modulus)]
    close(spectrum[0], (1 + u) ** e)
    assert max(abs(phase(z)) for z in spectrum) <= angle + 1e-9
    return spectrum


def check_exponent():
    denom = 10 ** 8
    upper_t = []
    for p in (3, 7, 11):
        # Locate an upper bound using floating point, then certify by integers.
        upper_num = ceil(denom * p ** (187 / 500)) + 1
        assert upper_num ** 500 >= denom ** 500 * p ** 187
        upper_power = Fraction(upper_num, denom)
        upper_sqrt = Fraction(isqrt(denom ** 2 * p) + 1, denom)
        assert upper_power < p
        upper_t.append(upper_sqrt * (upper_power - 1) / (p - upper_power))
    a, b, c = upper_t
    assert a * b + b * c + c * a < 1
    lower, upper = 0.0, 0.5
    for _ in range(60):
        s = (lower + upper) / 2
        cost = sum(atan(sqrt(p) * (p ** s - 1) / (p - p ** s)) for p in (3, 7, 11))
        if cost < pi / 2:
            lower = s
        else:
            upper = s
    return float(a * b + b * c + c * a), 1 - (lower + upper) / 4


def check_parity():
    primes = (3, 7, 11)
    m = prod(primes)
    c = 1 / tan(pi / (2 * (len(primes) - 1)))
    weights = [c / sqrt(p) for p in primes]
    square_tables = [{a * a % p for a in range(p)} for p in primes]
    real_row = []
    for x in range(m):
        pos, neg = [], []
        for p, u, squares in zip(primes, weights, square_tables):
            a = x % p
            b = (int(a == 0) + 2 * int(a != 0 and a in squares)) / p
            identity = u * (a == 0)
            pos.append(identity + b)
            neg.append(identity - b)
        real_row.append(prod(pos) - prod(neg))
    symmetric = [(a + real_row[-i]) / 2 for i, a in enumerate(real_row)]
    actual = {a * a % m for a in range(m)}
    assert all(abs(k) < 1e-13 or x in actual or -x % m in actual
               for x, k in enumerate(symmetric))
    eigen = [sum(x * exp(2j * pi * k * j / m) for j, x in enumerate(symmetric))
             for k in range(m)]
    assert all(z.real >= -1e-9 and abs(z.imag) < 1e-9 for z in eigen)
    assert eigen[0].real >= 2
    direct_bound = m * symmetric[0] / eigen[0].real
    assert direct_bound <= len(primes) * (c + 1 / sqrt(min(primes))) ** 2 * sqrt(m / min(primes))
    x, y, z = [sqrt(p * q) for p, q in ((3, 7), (3, 11), (7, 11))]
    close(direct_bound, (1 + x + y + z) / (1 + 1 / x + 1 / y + 1 / z))
    for primes in ((3, 7, 11, 19), (3, 7, 11, 19, 23), (103, 107, 127)):
        c = 1 / tan(pi / (2 * (len(primes) - 1)))
        weights = [c / sqrt(p) for p in primes]
        for freq in product((0, -1, 1), repeat=len(primes)):
            b = [1 if a == 0 else a * 1j / sqrt(p) for p, a in zip(primes, freq)]
            value = (prod(u + v for u, v in zip(weights, b)) -
                     prod(u - v for u, v in zip(weights, b))).real
            assert value >= -1e-12
    return m, direct_bound


def main():
    pairs = 0
    for p, h in ((3, 3), (7, 2), (11, 2)):
        _, count = odd_kernel(p, h, 0.61)
        pairs += count
    for e in range(1, 6):
        binary_kernel(e, 3 * pi / 8)
    factors = (binary_kernel(2, 0.52), odd_kernel(3, 2, 0.46)[0],
               odd_kernel(7, 2, 0.54)[0])
    mixed = [prod(z) for z in product(*factors)]
    assert min(z.real for z in mixed) > 0
    print(f"Odd directed square support: {pairs} ordered pairs.")
    print("Binary directed square support and spectrum: e=1 through 5.")
    print(f"Mixed product: {len(mixed)} eigenvalues, minimum real part {min(z.real for z in mixed):.9f}.")
    pair_sum, critical = check_exponent()
    print(f"Certified upper tangent pair sum < {pair_sum + 1e-9:.9f}; critical three-axis exponent {critical:.12f}.")
    m, bound = check_parity()
    print(f"Odd parity filter: support and all {m} direct DFT frequencies; independent-set upper certificate {bound:.9f}.")


if __name__ == "__main__":
    main()
