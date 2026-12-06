"""Exact tests of the finite arithmetic in the integer-period estimates."""

from fractions import Fraction
from math import gcd, isqrt


def squarefree_part(value):
    divisor = 2
    while divisor*divisor <= value:
        while value % (divisor*divisor) == 0:
            value //= divisor*divisor
        divisor += 1
    return value


def cyclically_free(points, period, k):
    squares = {r*r % period for r in range(1, isqrt(k*period) + 1)}
    return all((a-b) % period not in squares for a in points for b in points)


def check_arithmetic():
    cases = 0
    for period in range(1, 401):
        core = squarefree_part(period)
        for k in range(1, 41):
            assert cyclically_free([0], period, k) == (core > k)
            a = squarefree_part(k)
            d = squarefree_part(k*period)
            assert core == a*d // gcd(a, d)**2
            cases += 1
    assert cyclically_free([0, 2, 5], 75, 2)
    assert not cyclically_free([0], 75, 3)
    return cases


def check_coefficients():
    cases = 0
    for positives in range(1, 36):
        for negatives in range(positives):
            signs = [1]*positives + [-1]*negatives + [0, 0]
            n = positives+negatives
            total = positives-negatives
            coefficients = [1]
            for sign in signs:
                coefficients = [a + sign*b for a, b in
                                zip([*coefficients, 0], [0, *coefficients])]
            for j in range(1, n):
                assert ((j+1)*coefficients[j+1] ==
                        total*coefficients[j] - (n-j+1)*coefficients[j-1])
                if 4*j*n <= total**2:
                    assert coefficients[j+1] >= Fraction(total*coefficients[j], 2*(j+1))
                cases += 1
    return cases


if __name__ == "__main__":
    print("loop and squarefree-core pairs:", check_arithmetic())
    print("squarefree character coefficient comparisons:", check_coefficients())
    print("period 75 retains {0,2,5} at K=2; every point forbidden at K=3")
