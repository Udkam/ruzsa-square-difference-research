"""Exact checks for rational-square orbit counting and the two-stage construction."""

from fractions import Fraction
from itertools import combinations, product
from math import gcd, isqrt, lcm


def squarefree_part(n):
    assert n > 0
    root = 2
    while root * root <= n:
        while n % (root * root) == 0:
            n //= root * root
        root += 1
    return n


def rational_square(value):
    return (value >= 0 and isqrt(value.numerator) ** 2 == value.numerator
            and isqrt(value.denominator) ** 2 == value.denominator)


def check_classes(u, v, m):
    center = Fraction(u, v)
    classes = {}
    for x in range(m):
        n = center.denominator * x - center.numerator
        if not n:
            continue
        sign = 1 if n > 0 else -1
        d = squarefree_part(abs(n))
        classes.setdefault((sign, d), []).append(x)
    for (sign, d), members in classes.items():
        q = center.denominator
        assert gcd(d, q) == 1
        x0 = members[0] % d
        offset = (q * x0 - center.numerator) // d
        via_ap = []
        for x in range(x0, m, d):
            z = sign * (offset + q * ((x - x0) // d))
            if z > 0 and isqrt(z) ** 2 == z:
                via_ap.append(x)
        anchor = members[0] - center
        direct = [x for x in range(m) if x != center
                  and rational_square((x - center) / anchor)]
        assert members == via_ap == direct
    return len(classes)


def bounded_intermediate(target):
    pairs = list(combinations(target, 2))
    h = 2
    while any(rational_square(Fraction(abs(d-e) * (h*h*d*e-1))) for d, e in pairs):
        h += 1
    den = lcm(*(h*d+1 for d in target))
    points = {d: h * (den * (h*d-1) // (h*d+1)) ** 2 for d in target}
    for d, e in pairs:
        factor = Fraction(2*h*den, (h*d+1)*(h*e+1)) ** 2
        gap = abs(points[d]-points[e])
        assert gap == factor * abs(d-e) * (h*h*d*e-1)
        assert isqrt(gap) ** 2 != gap
    for d, x in points.items():
        assert (h*den*den-x) * Fraction(h*d+1, 2*h*den) ** 2 == d
    return h, points


def check_projective_classes():
    checked = 0
    for a, b, c, d in product(range(-2, 3), repeat=4):
        determinant = a*d - b*c
        if not a*c or not determinant:
            continue
        for x in range(24):
            top, bottom = a*x+b, c*x+d
            if not top or not bottom:
                continue
            value = top*bottom
            kernel = (1 if value > 0 else -1) * squarefree_part(abs(value))
            y = isqrt(value // kernel)
            assert kernel*y*y == value
            assert rational_square(Fraction(top, bottom) / kernel)
            assert (2*a*c*x+a*d+b*c)**2 - a*c*kernel*(2*y)**2 == determinant**2
            checked += 1
    return checked


def check_square_class_pivots():
    def multiply_kernels(left, right):
        common = gcd(left, right)
        return (left // common) * (right // common)

    pivots = (2, 3, 5, 7)
    space = {1}
    for generator in (6, 15, 35, 77):
        space |= {multiply_kernels(kernel, generator) for kernel in space}
    cosets = [{multiply_kernels(kernel, label) for kernel in space}
              for label in (1, 13, 17)]
    allowed = set.union(*cosets)
    for coset in cosets:
        patterns = {tuple(p for p in pivots if kernel % p == 0) for kernel in coset}
        assert len(patterns) == len(coset) == 2**len(pivots)

    light = heavy = 0
    width = 13
    for v in range(1, 8):
        for u in range(-250, 251):
            if gcd(u, v) != 1:
                continue
            first_crossings = set()
            for x in range(width):
                n = v*x-u
                if not n:
                    continue
                kernel = squarefree_part(abs(n))
                if kernel not in allowed:
                    continue
                modulus = 1
                for p in pivots:
                    if kernel % p == 0:
                        modulus *= p
                        if modulus > width:
                            break
                assert n % modulus == 0 and gcd(modulus, v) == 1
                if modulus > width:
                    assert modulus not in first_crossings
                    first_crossings.add(modulus)
                    heavy += 1
                else:
                    x0 = x % modulus
                    reduced_center = (u-v*x0) // modulus
                    j = (x-x0) // modulus
                    assert gcd(reduced_center, v) == 1
                    assert n // modulus == v*j-reduced_center
                    assert squarefree_part(abs(v*j-reduced_center)) == kernel // modulus
                    light += 1
    assert light and heavy
    return light, heavy


if __name__ == "__main__":
    partitions = sum(check_classes(u, v, 47)
                     for v in range(1, 19) for u in range(-24, 25) if gcd(u, v) == 1)
    print(f"Validated {partitions} signed orbit classes in integer windows of size 47.")
    for n in range(2, 33):
        bounded_intermediate(range(1, n+1))
    print("Bounded-height construction recovered every point of 31 consecutive intervals.")
    witnesses = {2: (3, 2), 5: (9, 4), 7: (8, 3)}
    mid = [x*x for x, _ in witnesses.values()]
    assert all(isqrt(abs(x-y))**2 != abs(x-y) for x, y in combinations(mid, 2))
    assert all(Fraction(x*x-1, y*y) == d for d, (x, y) in witnesses.items())
    print("The three intermediate squares 9, 81, 64 recover the legal target 2, 5, 7.")
    print(f"Validated the projective square-class norm identity on {check_projective_classes()} inputs.")
    light, heavy = check_square_class_pivots()
    print(f"Validated {light} small and {heavy} first-crossing pivot cases.")
