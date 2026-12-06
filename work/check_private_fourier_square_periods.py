"""Check the fixed-marginal Fourier support examples on the full integer intervals."""

from functools import cache
from itertools import combinations
from math import gcd, isqrt


@cache
def square_residues(modulus):
    return frozenset(root*root % modulus for root in range(modulus))


def protected(difference, modulus):
    squares = square_residues(modulus)
    return difference % modulus not in squares and -difference % modulus not in squares


def check_certificate(points, moduli):
    return all(protected(y-x, gcd(moduli[i], moduli[j]))
               for (i, x), (j, y) in combinations(enumerate(points), 2))


def capacity(width):
    squares = [r*r for r in range(1, isqrt(width-1)+1)]
    return max(mask.bit_count() for mask in range(1 << width)
               if all(not (mask & (mask >> d)) for d in squares))


def private_solution(points, budget):
    # Every square at one's own modulus also survives reduction to the pairwise gcd.
    candidates = {
        x: [m for m in range(1, budget+1)
            if all(protected(x-y, m) for y in points if x != y)] for x in points
    }
    ordered = sorted(points, key=lambda x: len(candidates[x]))

    def visit(index, assigned):
        if index == len(ordered):
            return dict(assigned)
        x = ordered[index]
        for m in candidates[x]:
            if all(protected(x-y, gcd(m, other)) for y, other in assigned):
                result = visit(index+1, assigned+[(x, m)])
                if result is not None:
                    return result
        return None

    return visit(0, [])


def check():
    first = (0, 2, 5, 7)
    assert capacity(8) == len(first)
    factors = (17*3*7, 17*3*7, 17*7*11, 17*7*11)
    assert check_certificate(first, factors)
    for pair in ((3, 7), (7, 11)):
        assert all(not protected(2, prime) for prime in (17, *pair))
        assert protected(2, pair[0]*pair[1])
    assert (1+1j)**3 == -2+2j
    print("I8 has a true maximum with two genuine two-prime direction witnesses.")

    second = (0, 2, 5, 8, 10, 13, 15)
    assert capacity(16) == len(second)
    private = tuple(25 if x in (0, 5, 10, 15) else 40 for x in second)
    assert check_certificate(second, private)
    assert private_solution(second, 39) is None
    assert check_certificate(second, (104,)*len(second))
    assert all(not check_certificate(second, (m,)*len(second)) for m in range(1, 104))
    print("I16 true maximum: minimum common modulus 104, minimum private maximum modulus 40.")


if __name__ == "__main__":
    check()
