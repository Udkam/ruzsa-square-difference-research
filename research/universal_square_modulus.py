"""Find the least square modulus recognizing ordinary squares on [-H, H]."""

from math import isqrt


def prime_powers_of_square(root):
    """Return the prime and its exponent in root squared."""
    remaining = root
    factors = []
    p = 2
    while p * p <= remaining:
        exponent = 0
        while remaining % p == 0:
            remaining //= p
            exponent += 2
        if exponent:
            factors.append((p, exponent))
        p = 3 if p == 2 else p + 2
    if remaining > 1:
        factors.append((remaining, 2))
    return factors


def is_local_square(d, p, exponent):
    residue = d % (p**exponent)
    if residue == 0:
        return True
    valuation = 0
    while residue % p == 0:
        residue //= p
        valuation += 1
    if valuation % 2:
        return False
    if p == 2:
        return residue % (2 ** min(3, exponent - valuation)) == 1
    return pow(residue, (p - 1) // 2, p) == 1


def least_moduli(bounds):
    pending = sorted(set(bounds))
    largest = pending[-1]
    nonsquares = [
        d
        for h in range(1, largest + 1)
        for d in (-h, h)
        if d < 0 or isqrt(d) ** 2 != d
    ]
    root = 0
    while pending:
        root += 1
        factors = prime_powers_of_square(root)
        first_miss = next(
            (abs(d) for d in nonsquares if all(is_local_square(d, *f) for f in factors)),
            largest + 1,
        )
        while pending and pending[0] < first_miss:
            yield pending.pop(0), root**2


def check_local_test():
    for root in range(1, 101):
        modulus = root**2
        factors = prime_powers_of_square(root)
        by_enumeration = {r * r % modulus for r in range(modulus)}
        for residue in range(modulus):
            assert (residue in by_enumeration) == all(
                is_local_square(residue, *f) for f in factors
            )


if __name__ == "__main__":
    check_local_test()
    for bound, modulus in least_moduli([2, 4, 8, 16, 32, 64, 128]):
        print(f"H={bound:3}  P={modulus:8}  sqrt(P)={isqrt(modulus)}")
