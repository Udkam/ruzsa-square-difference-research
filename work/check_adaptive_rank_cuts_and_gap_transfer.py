"""Finite checks of the rank-cut construction and the square-free window cover."""

from fractions import Fraction
from itertools import combinations, product
from math import isqrt, log
from random import Random

from check_equal_residue_translate_families import (
    is_square_distance,
    largest_independent_set,
    point_set,
)


def prefix_codes(arity, depths):
    free = {()}
    words = []
    for depth in depths:
        root = max((w for w in free if len(w) <= depth), key=lambda w: (len(w), w))
        free.remove(root)
        while len(root) < depth:
            free.update(root + (b,) for b in range(1, arity))
            root += (0,)
        words.append(root)
    for u, v in combinations(words, 2):
        assert u[:len(v)] != v and v[:len(u)] != u
    return words


def check_online_codes():
    count = 0
    for arity in (2, 3):
        for depths in product((1, 2, 3, 4), repeat=6):
            if sum(Fraction(1, arity**k) for k in depths) > 1:
                continue
            prefix_codes(arity, depths)
            count += 1
    return count


def check_adaptive_layout():
    small = [0, 2, 8, 14, 77, 79, 85, 96, 103, 109, 111, 181]
    residues = {x*x % 205 for x in range(205)}
    assert all((x-y) % 205 not in residues for x in small for y in small if x != y)
    base = 205**2
    letters = [a + 205*b for b in range(205) for a in small]
    assert len(set(letters)) == 2460
    rank = 75
    scale = 2500 * base**4
    exact = [0, 2, 5, 7, 10]
    for d in range(5, rank+1):
        target = isqrt(scale**2 * d**3)
        exact.append(target + (5-target) % 25)
    N = exact[rank]
    answers = {0: 0, rank: N}

    def isolated(i):
        if i in answers:
            return
        start = i*N//(5*rank)*5
        while any(is_square_distance(start, other) for other in answers.values()):
            start += 5
        answers[i] = start

    # Choose some later requests as a function of an already returned coordinate.
    for i in (2, 16, 32, 64, 71):
        isolated(i)
    packets = [(5, 12), (39, 56), (14 + answers[32] % 4, 26), (51, 65)]
    depths = (2, 1, 3, 2)
    words = prefix_codes(len(letters), depths)
    for (left, right), word in zip(packets, words):
        word_value = sum(letters[ix] * base**j for j, ix in enumerate(word))
        for num, i in enumerate(range(left, right+1)):
            if i in answers:
                continue
            # Distinct lower residues inside each packet suffice in this finite case.
            residue = 2 + 25 * (word_value + base**len(word) * letters[num])
            step = 25 * base**(len(word)+1)
            answers[i] = residue + (i*N//rank-residue)//step*step
        isolated(29 + (answers[left] % 5))
    for (i, x), (j, y) in combinations(sorted(answers.items()), 2):
        assert y-x >= exact[j-i] and not is_square_distance(x, y)
    assert all(64*abs(rank*x-i*N) <= N for i, x in answers.items())
    return len(answers)


def check_gap_covers():
    digits = [a+5*b for a in (0, 2) for b in range(5)]
    rng = Random(205)
    count = 0
    for d in range(3, 25):
        solve = largest_independent_set(d)
        seed = point_set(solve((1 << d)-1))
        # For these small examples sample the true shifts until every block is hit.
        for _ in range(10000):
            points = set()
            for a in digits:
                shift = rng.randrange(-(d-1), d)
                points.update(a+25*(x+shift) for x in seed if 0 <= x+shift < d)
            if len({x//25 for x in points}) != d:
                continue
            assert all(not is_square_distance(x, y) for x, y in combinations(points, 2))
            ordered = [-1, *sorted(points), 25*d]
            assert max(y-x-1 for x, y in zip(ordered, ordered[1:])) < 50
            count += 1
            break
        else:
            raise AssertionError(f"No cover in the test sample for d={d}")
    return count


if __name__ == "__main__":
    rho = log(2460)/log(42025)
    gamma = 0.75807627
    exponent = 0.24*rho/(1-gamma)
    assert exponent > 0.7275
    print(f"Online prefix histories: {check_online_codes()}")
    print(f"Mixed-query rank layout: {check_adaptive_layout()} points, all pairs checked")
    print(f"Actual square-free covers: {check_gap_covers()}")
    print(f"Continuous rank exponent {exponent:.12f}; gap exponent {(1-gamma)/(rho+1-gamma):.12f}")
