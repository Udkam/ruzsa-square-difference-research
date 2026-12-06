from cmath import exp
from functools import cache
from itertools import combinations, product
from math import atan, isclose, pi, sqrt, tan


def longest_ordered_table(p: int) -> tuple[int, ...]:
    squares = {x * x % p for x in range(p)}

    @cache
    def extend(mask: int) -> tuple[int, ...]:
        candidates = (
            x for x in range(p)
            if all(not (mask & (1 << y)) or (x - y) % p not in squares for y in range(p))
        )
        return max(((x, *extend(mask | 1 << x)) for x in candidates),
                   key=len, default=())

    return extend(0)


def check_odd_layout(p: int, depth: int) -> int:
    modulus = p ** (2 * depth)
    squares = {x * x % modulus for x in range(modulus)}
    table = longest_ordered_table(p)
    directional = p % 4 == 3
    rows = []
    for index, even in enumerate(product(table, repeat=depth)):
        for odd in product(range(p), repeat=depth):
            residue = sum((a + p * b) * p ** (2 * j)
                          for j, (a, b) in enumerate(zip(even, odd)))
            rows.append((residue, index if directional else 0))
    assert len({r for r, _ in rows}) == (p * len(table)) ** depth
    if directional:
        for slot in range(len(table) ** depth):
            assert sum(index == slot for _, index in rows) == p ** depth
    for (a, slot_a), (b, slot_b) in combinations(rows, 2):
        assert (b - a) % modulus not in squares or slot_b < slot_a
        assert (a - b) % modulus not in squares or slot_a < slot_b
    return len(rows) * (len(rows) - 1) // 2


def valuation(p: int, x: int) -> int:
    count = 0
    while x % p == 0:
        count += 1
        x //= p
    return count


def check_shells(p: int, depth: int, angle: float) -> int:
    modulus = p ** (2 * depth)
    if p % 4 == 3:
        ratio = 1 + (p - 1) / (1 + sqrt(p) / tan(angle))
    else:
        ratio = sqrt(p)
    shells = [set() for _ in range(depth)]
    for y in range(1, modulus):
        residue = y * y % modulus
        if residue:
            shells[depth - 1 - valuation(p, residue) // 2].add(residue)
    masses = [(ratio - 1) * ratio ** j for j in range(depth)]
    assert isclose(1 + sum(masses), ratio ** depth)
    frequencies = {
        x * p ** j for j in range(2 * depth) for x in range(1, 9)
        if x % p and x * p ** j < modulus
    }
    if p % 4 == 3:
        target = pi / 4
        desired_ratio = sqrt(p)
        exact_angle = atan(sqrt(p) * (desired_ratio - 1) / (p - desired_ratio))
        assert isclose(target, exact_angle)
    for frequency in frequencies:
        frequency_order = valuation(p, frequency)
        coefficient = 1 + 0j
        for index, shell in enumerate(shells, start=1):
            harmonic = sum(exp(-2j * pi * (frequency * x % modulus) / modulus)
                           for x in shell) / len(shell)
            if frequency_order >= 2 * index:
                assert abs(harmonic - 1) < 1e-9
            if p == 2:
                if frequency_order < 2 * index - 3:
                    assert abs(harmonic) < 1e-9
                elif frequency_order == 2 * index - 3:
                    assert isclose(abs(harmonic.real), 1 / sqrt(2), abs_tol=1e-9)
                    assert isclose(abs(harmonic.imag), 1 / sqrt(2), abs_tol=1e-9)
                elif frequency_order == 2 * index - 2:
                    assert isclose(abs(harmonic.imag), 1, abs_tol=1e-9)
                elif frequency_order == 2 * index - 1:
                    assert abs(harmonic + 1) < 1e-9
            elif frequency_order < 2 * index - 1:
                assert abs(harmonic) < 1e-9
            coefficient += masses[index - 1] * harmonic
        if angle == 0:
            assert abs(coefficient.imag) < 1e-8 and coefficient.real >= -1e-8
        else:
            assert coefficient.real + 1e-8 >= abs(coefficient.imag) / tan(angle)
    return len(frequencies)


def check_lifted_row_counts() -> int:
    dyadic = {0: 1, 4: sqrt(2) - 1, 1: (2 - sqrt(2)) / 2, 9: (2 - sqrt(2)) / 2}
    odd = {x * x % 25: (sqrt(5) - 1) / 10 for x in range(1, 25) if x % 5}
    odd[0] = 1
    modulus = 400
    kernel = [dyadic.get(x % 16, 0) * odd.get(x % 25, 0) for x in range(modulus)]
    checks = 0
    for binary_period, odd_period in product((1, 4, 16), (1, 25)):
        period = binary_period * odd_period
        count = modulus // period
        for residue in {0, min(1, period - 1), period - 1}:
            lifts = range(residue, modulus, period)
            energy = sum(kernel[(y - x) % modulus] for x in lifts for y in lifts)
            assert isclose(energy, count ** 1.25, rel_tol=1e-10)
            checks += 1
    return checks


if __name__ == "__main__":
    pairs = sum(check_odd_layout(p, depth) for p, depth in
                ((3, 1), (3, 2), (3, 3), (5, 2), (7, 2), (11, 2), (13, 2)))
    modes = sum(check_shells(2, depth, 3 * pi / 8) for depth in range(1, 7))
    modes += sum(check_shells(p, depth, angle) for depth in (1, 2)
                 for p in (3, 5, 7, 11, 13)
                 for angle in ((0.18, pi / 4) if p % 4 == 3 else (0,)))
    assert 6 ** 1000 < 16 ** 647
    assert 81 ** 20 < 25 ** 20 * 4 ** 17 and 5 * 25 ** 2 < 56 ** 2
    lift_checks = check_lifted_row_counts()
    print(f"Checked {pairs:,} exact layout pairs, {modes:,} numerical Fourier modes, "
          f"and {lift_checks} variable-period row-energy identities.")
