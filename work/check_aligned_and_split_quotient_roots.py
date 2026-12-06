"""Verify the joint quotient normalization and linear prime-square lift."""

from itertools import product
from math import isqrt, prod


def roots_near(distance, width, prime):
    low = isqrt(distance - width)
    low += low**2 < distance - width
    high = isqrt(distance + width)
    first = (low + prime - 1) // prime * prime
    return range(first, high + 1, prime)


def verify_lift(distance, primes, roots):
    modulus = prod(primes)
    assert distance % modulus**2 == 0
    singleton = next(i for i, root in enumerate(roots) if roots.count(root) == 1)
    anchor = roots[singleton]
    anchor_prime = primes[singleton]
    root_base = anchor % modulus
    lift_index = (anchor - root_base) // modulus
    residual = distance - anchor**2
    assert residual % anchor_prime**2 == 0
    for prime, other_root in zip(primes, roots):
        if prime == anchor_prime:
            continue
        offset = other_root - anchor
        assert 0 < abs(offset) < prime
        assert (root_base + offset) % prime == 0
        assert (root_base**2 + residual) % prime == 0
        constant = (root_base**2 + residual) // prime
        coefficient = 2 * root_base * (modulus // prime)
        solutions = [index for index in range(prime)
                     if (constant + coefficient * index) % prime == 0]
        assert solutions == [lift_index % prime]


def check_split_intervals(primes, lower, width):
    modulus = prod(primes)
    assert width < modulus**2 and 2 * width < lower
    assert width**2 < min(primes)**2 * (lower - width)
    signatures, has_repeat = 0, False
    for quotient in range((lower + modulus**2 - 1) // modulus**2,
                          2 * lower // modulus**2 + 1):
        if isqrt(quotient)**2 == quotient:
            continue
        distance = modulus**2 * quotient
        for roots in product(*(roots_near(distance, width, prime) for prime in primes)):
            assert len(set(roots)) in (2, 3)
            has_repeat |= len(set(roots)) == 2
            verify_lift(distance, primes, roots)
            signatures += 1
    return signatures, has_repeat


def check_aligned_empty():
    primes = (3, 5, 7, 11)
    modulus = prod(primes)
    checked = 0
    for quotient in range(2, 401):
        if isqrt(quotient)**2 == quotient:
            continue
        distance = modulus**2 * quotient
        width = isqrt(distance) // 2
        assert width < modulus**2 and width**2 < distance - width
        assert not all(roots_near(distance, width, prime) for prime in primes)
        checked += 1
    return checked


if __name__ == "__main__":
    scales = ((17_729_283, 45_373), (29_548_805, 44_795), (35_458_566, 56_066),
              (59_097_610, 69_121), (65_007_371, 76_007))
    checked = [check_split_intervals((11, 13, 17), lower, width) for lower, width in scales]
    assert any(repeated for _, repeated in checked)
    assert sum(count for count, _ in checked) > 0
    print(f"Four grids: joint event empty on {check_aligned_empty()} legal distances.")
    print(f"Three grids: verified {sum(count for count, _ in checked)} split-root signatures in {len(scales)} intervals.")
