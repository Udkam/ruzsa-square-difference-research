"""Check all phases via quotient endpoints, and independently invert the square equation."""

from itertools import combinations
from math import isqrt


def candidates(width):
    root = isqrt(isqrt(width))
    assert root**4 == width
    return [t for t in range(root, 2 * root + 1) if all(t % j for j in range(2, isqrt(t) + 1))]


def bad_at(width, t):
    radix = t**2
    bad = set()
    for r in range(1, isqrt(4 * width + 3 * radix) + 1):
        near = r**2 // (4 * radix)
        for increment in (near, near + 1):
            d = r**2 - 3 * radix * increment
            if not (increment >= 1 and 1 <= d <= width and isqrt(d) ** 2 != d):
                continue
            if abs(d - radix * increment) < radix:
                bad.add(d)
    return bad


def check_direct(width, t, by_inverse):
    radix = t**2
    by_quotients = set()
    for d in range(1, width + 1):
        if isqrt(d) ** 2 == d:
            continue
        for j in {d // radix, (d + radix - 1) // radix}:
            image_difference = d + 3 * radix * j
            if isqrt(image_difference) ** 2 == image_difference:
                by_quotients.add(d)
    assert by_inverse == by_quotients


def check_width(root):
    width = root**4
    primes = candidates(width)
    bad = {t: bad_at(width, t) for t in primes}
    if root <= 20:
        for t in primes:
            check_direct(width, t, bad[t])
    assert all(t**2 + 4 * t + 1 in bad[t] for t in primes)
    # Exhaustively find the smallest successful subfamily on this finite instance.
    for count in range(1, len(primes) + 1):
        for roots in combinations(primes, count):
            if not set.intersection(*(bad[t] for t in roots)):
                return width, roots
    raise AssertionError("No covering family in the test interval")


if __name__ == "__main__":
    for root in (16, 20, 32, 64, 128):
        width, roots = check_width(root)
        print(f"N={width}, smallest finite witness uses {len(roots)} roots: {roots}")
