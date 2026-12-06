"""Verify the two-axis overlap Gram spectrum and the actual mod-25 contrast."""

from itertools import combinations, product
from math import sqrt
from random import Random

import numpy as np


def sign(diff, p):
    if diff % p == 0:
        return 0
    return 1 if pow(diff % p, (p-1)//2, p) == 1 else -1


def first_changed(x,y):
    return next((j for j,(u,v) in enumerate(zip(x,y)) if u != v),None)


def compatible(left,right):
    x,z = left
    y,w = right
    j = first_changed(x,y)
    return j is not None and sign(y[j]-x[j],3)*sign(w-z,7) == -1


def make_gram(depth, coefficients):
    labels = list(product(product(range(3), repeat=depth),range(7)))
    matrix = np.eye(len(labels))
    allowed = []
    for (i,left),(j,right) in combinations(enumerate(labels),2):
        if compatible(left,right):
            level = first_changed(left[0],right[0])
            matrix[i,j] = matrix[j,i] = coefficients[level]/3**(depth-level-1)
            allowed.append((left,right))
    return labels,matrix,allowed


def verify_gram(depth, coefficients):
    labels,matrix,allowed = make_gram(depth,coefficients)
    row_sum = 1+6*sum(coefficients)
    assert np.allclose(np.sum(matrix,axis=1),row_sum)
    assert np.allclose(np.diag(matrix),1)
    actual = np.linalg.eigvalsh(matrix)
    assert actual[0] > -1e-9 and abs(actual[-1]-row_sum) < 1e-9
    levels = [
        (1+3*(-u+2*sum(coefficients[j+1:])),
         1-((sqrt(21)-1)*u+2*sum(coefficients[j+1:]))/2)
        for j,u in enumerate(coefficients)
    ]
    minimum = min(1-sum(coefficients),*(value for level in levels for value in level))
    assert abs(actual[0]-minimum) < 1e-9
    return labels,allowed,row_sum


def recurrence(depth):
    coeffs = [1/3]
    rho = 2/(sqrt(21)-1)
    for _ in range(depth-1):
        coeffs.append(rho*(1-sum(coeffs)))
    return list(reversed(coeffs))


def evalu(word,prime):
    return sum(digit*prime**(2*j) for j,digit in enumerate(word))


def check_exact_composition(labels, allowed):
    rng = Random(1371)
    p_square = {r*r % 3**12 for r in range(3**12)}
    q_square = {r*r % 7**6 for r in range(7**6)}
    checks = 0
    for _ in range(600):
        left,right = [],[]
        for stage in range(3):
            if rng.randrange(2):
                a,b = rng.choice(allowed)
            else:
                a = b = rng.choice(labels)
            left.append(a)
            right.append(b)
        if left == right:
            continue
        low_l = tuple(d for x,_ in left for d in x)
        low_r = tuple(d for x,_ in right for d in x)
        p_diff = evalu(low_r,3)-evalu(low_l,3)
        q_diff = evalu([q for _,q in right],7)-evalu([q for _,q in left],7)
        assert not (p_diff % 3**12 in p_square and q_diff % 7**6 in q_square)
        assert not (-p_diff % 3**12 in p_square and -q_diff % 7**6 in q_square)
        checks += 1
    return checks


def check_real_mod_25():
    palette = [set() for _ in range(5)]
    for i in range(5):
        palette[i].update({2*i,2*i+1})
        palette[(i+1)%5].update({2*i,2*i+1})
    for i,color in zip((0,2,4,1,3),(0,1,0,1,2)):
        palette[i].add(10+color)
    colors = {x+5*y: color for x,row in enumerate(palette)
              for y,color in enumerate(sorted(row))}
    assert len(colors) == 25 and len(set(colors.values())) == 13
    squares = {r*r % 25 for r in range(25)}
    for (x,c),(y,d) in combinations(colors.items(),2):
        assert c != d or ((y-x)%25 in squares and (x-y)%25 in squares)
    assert 52**2 < 25**2*5
    return len(colors)


if __name__ == "__main__":
    labels,allowed,r = verify_gram(2,(1/3,1/3))
    assert len(labels) == 63 and r == 5
    print("Rational-overlap Gram, labels, allowed pairs, handle:",len(labels),len(allowed),r)
    print("Recursive depths and handle values:",[(a,verify_gram(a,recurrence(a))[2]) for a in range(1,5)])
    print("Exact composite both-direction avoidance checks:",check_exact_composition(labels,allowed))
    print("Actual mod-25 guard coloring verified on labels:",check_real_mod_25())
