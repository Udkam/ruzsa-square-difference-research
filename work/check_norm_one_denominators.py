"""Check the norm-one grid in real quadratic fields with exact integer comparisons."""
from fractions import Fraction
from math import gcd, isqrt


def reduce_element(a, b, den):
    factor = gcd(gcd(a, b), den)
    return a // factor, b // factor, den // factor


def multiply(h, left, right):
    a, b, den = left
    c, e, scale = right
    return reduce_element(a*c + h*b*e, a*e + b*c, den*scale)


def inverse(z):
    a, b, den = z
    return a, -b, den


def at_least(h, z, target):
    a, b, den = z
    # Sign of (a - den*target) + b sqrt(h).
    u = a*target.denominator - den*target.numerator
    v = b*target.denominator
    if v >= 0:
        return u >= 0 or h*v*v >= u*u
    return u >= 0 and u*u >= h*v*v


def basic_factor(h, a, b):
    norm = a*a - h*b*b
    return reduce_element(a*a + h*b*b, 2*a*b, abs(norm))


def coarse_factor(h, target):
    inv = target < 1
    threshold = 1/target if inv else target
    base = isqrt(h)
    offset, divisor, digit = 0, 1, base
    prev_a, prev_b, a, b = 0, 1, 1, 0
    prev = (1, 0, 1)
    while True:
        prev_a, a = a, digit*a + prev_a
        prev_b, b = b, digit*b + prev_b
        cur = basic_factor(h, a, b)
        assert cur[2] <= 2*base + 3
        if at_least(h, cur, threshold):
            return inverse(cur) if inv else prev
        prev = cur
        offset = divisor*digit - offset
        divisor = (h - offset*offset)//divisor
        digit = (base + offset)//divisor


def check(h, target):
    w = isqrt(h) + 1 + 8
    beta = multiply(h, basic_factor(h, w, 1), inverse(basic_factor(h, w+1, 1)))
    assert at_least(h, beta, Fraction(1))
    assert not at_least(h, beta, Fraction(9, 8))
    result = coarse_factor(h, target)
    clearing = result[2]
    fine_den = (w*w-h)*((w+1)**2-h)
    count = 0
    while not at_least(h, result, target):
        result = multiply(h, result, beta)
        clearing *= fine_den
        count += 1
    assert not at_least(h, result, target*Fraction(9, 8))
    a, b, den = result
    assert a*a - h*b*b == den*den and clearing % den == 0
    return count


def root_class_checks():
    checked = 0
    for q in range(1, 81):
        primes = [p for p in range(2, q+1) if q % p == 0 and
                  all(p % r for r in range(2, isqrt(p)+1))]
        modulus = q*q
        histogram = [0]*modulus
        for r in range(modulus):
            histogram[r*r % modulus] += 1
        for clearing in range(1, 121):
            bound = 2**(len(primes)+1)*gcd(q, clearing)
            assert histogram[clearing*clearing % modulus] <= bound
            checked += 1
    return checked


if __name__ == "__main__":
    tests = [Fraction(2)**e * Fraction(11, 13) for e in range(-48, 49, 4)]
    fields = [h for h in range(2, 161) if isqrt(h)**2 != h]
    counts = [check(h, target) for h in fields for target in tests]
    print(f"{len(fields)} radicands, {len(counts)} norm-one grid checks, "
          f"maximum fine steps {max(counts)}")
    print(f"{root_class_checks()} square root residue counts checked")
