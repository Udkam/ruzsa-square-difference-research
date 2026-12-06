"""Finite checks for physical residue trees and variable nonsquare renewal."""

from collections import defaultdict
from decimal import Decimal, localcontext
from functools import cache
from itertools import combinations
from math import gcd

from check_local_exchange_packing import bits, independent_masks, square


@cache
def square_residues(modulus):
    return {a*a % modulus for a in range(modulus)}


def split(points, modulus, prime, digits):
    child_modulus = modulus * prime**digits
    groups = defaultdict(list)
    for x in points:
        groups[x % child_modulus].append(x)
    return child_modulus, sorted(groups.values(), key=min)


def cross_legal(groups, p_power):
    squares = square_residues(p_power)
    return all(abs(x-y) % p_power not in squares
               for left, right in combinations(groups, 2) for x in left for y in right)


def coefficient_checks():
    checks = 0
    for p, digits, v in ((2, 1, 0), (2, 2, 0), (2, 3, 0), (2, 2, 2),
                         (2, 3, 2), (2, 1, 1), (3, 1, 0), (3, 1, 1),
                         (5, 1, 0), (7, 1, 0), (13, 1, 0), (17, 1, 0)):
        for unit in (1, 5 if p != 5 else 3):
            m = p**v * unit
            for mask in range(1, 1 << 11):
                points = [m*j+1 for j in bits(mask)]
                _, groups = split(points, m, p, digits)
                if not cross_legal(groups, p**(v+digits)):
                    continue
                if v % 2 == 0:
                    if p == 2:
                        assert len(groups) <= (1, 3, 4)[digits-1]
                        if digits == 2 and len(groups) == 3:
                            assert all(max(a) < min(b) for a, b in zip(groups, groups[1:]))
                    elif p % 4 == 1:
                        assert len(groups)**2 <= p
                    else:
                        assert len(groups)**2 <= 3*p
                        assert all(max(a) < min(b) for a, b in zip(groups, groups[1:]))
                checks += 1
    return checks


def squarefree_kernel(m):
    s = 1
    d = 2
    while m > 1:
        parity = 0
        while m % d == 0:
            m //= d
            parity ^= 1
        if parity:
            s *= d
        d += 1
    return s


def potential_checks():
    gamma = Decimal(4)/5
    kappa = gamma-Decimal(3)/4

    def potential(points, m):
        s = squarefree_kernel(m)
        length = 1+(max(points)-min(points))//m
        return (Decimal(s)**(1-gamma) * Decimal(length)**gamma
                * Decimal(m*s)**kappa), length

    def visit(points, m, choices):
        parent, length = potential(points, m)
        if len(points) < 2:
            return 0
        for p, digits in choices:
            v, rest = 0, m
            while rest % p == 0:
                v += 1
                rest //= p
            if p == 2 and v % 2:
                digits = 1
            child_m, groups = split(points, m, p, digits)
            if len(groups) < 2 or not cross_legal(groups, p**(v+digits)):
                continue
            q = p**digits
            correction = ((1+Decimal(q*q)/length)**gamma if v % 2 == 0 else 1)
            assert sum(potential(g, child_m)[0] for g in groups) <= (
                parent * correction * (1+Decimal("1e-55")))
            return 1 + sum(visit(g, child_m, choices) for g in groups)
        return 0

    result = 0
    choices = [(2, 2), (2, 3), (3, 1), (5, 1), (7, 1)]
    with localcontext() as ctx:
        ctx.prec = 68
        for length in range(4, 13):
            for mask in independent_masks(length):
                if mask == 0:
                    continue
                points = list(bits(mask))
                for j in range(len(choices)):
                    result += visit(points, 1, choices[j:]+choices[:j])
    return result


def renewal_checks():
    tables = [((0, 5), (2, 5)), ((0, 5), *((2+5*i, 25) for i in range(5)))]
    for table in tables:
        for (x, m), (y, n) in combinations(table, 2):
            g = gcd(m, n)
            assert (x-y) % g not in square_residues(g)
            assert (y-x) % g not in square_residues(g)
        for bound in range(1, 181):
            points = []
            total = 0
            for x, m in table:
                s = squarefree_kernel(m)
                step = m*s
                d = bound//step
                seed = list(bits(max(independent_masks(d), key=int.bit_count)))
                total += s*len(seed)
                for j in range(s):
                    r = (x + m*j) % step
                    points.extend(r+step*i for i in seed)
            assert len(points) == total and all(0 <= x < bound for x in points)
            assert len(set(points)) == total
            assert all(not square(abs(x-y)) for x, y in combinations(points, 2))
    return 360


if __name__ == "__main__":
    print(f"{coefficient_checks()} exact local residue and order checks.")
    print(f"{potential_checks()} finite tree potential checks.")
    print(f"{renewal_checks()} direct integer checks for the nonsquare-period recurrence.")
