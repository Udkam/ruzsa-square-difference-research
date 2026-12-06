"""Verify exact exterior costs using actual square edges and independent enumeration."""

from functools import cache
from itertools import combinations
from math import isqrt

from check_two_sided_exterior_trees import edge, independent_subsets, legal


def is_prime(p):
    return p > 1 and all(p % d for d in range(2, isqrt(p) + 1))


@cache
def root_class(p, t):
    return next(r for r in range(1, p) if (r*r + 2*t) % p == 0)


def candidates(length, y, t):
    root = isqrt(length)
    for p in range((root + 61)//62, root//61 + 1):
        if p % 8 != 1 or not is_prime(p):
            continue
        r0 = root_class(p,t)
        u = 8*p + r0
        if u % 2 == 0:
            u += p
        v = (u*u + 2*t)//p
        r, s = (v+p)//2, (v-p)//2
        x, z = y-r*r, y-t-s*s
        assert r*r-s*s == u*u+2*t
        assert length//4 <= x < z <= 3*length//4
        assert not edge(x,z) and not edge(x,z+t)
        assert edge(x+t,z)
        yield x,z


def separated(xs, ys):
    return all(a != b and not edge(a,b) for a in xs for b in ys)


def planted(length, quotas, t):
    phases = set()
    labels = []
    old = set()
    for y,k in quotas.items():
        for _ in range(k):
            pair = next((pair for pair in candidates(length,y,t)
                         if separated({x+e for x in pair for e in (0,t)}, phases)))
            phases.update(x+e for x in pair for e in (0,t))
            labels.append((y,pair))
            old.update(pair)
    assert legal(old)
    return tuple(labels),old,phases


def brute_gadget(pair, B, t):
    available = [(p, p+t) for p in pair]
    possible = [(i,x) for i,row in enumerate(available) for x in row
                if separated({x}, B)]
    answer = 0
    for i in range(1,3):
        for group in combinations(possible,i):
            positions = {x for _,x in group}
            if len({j for j,_ in group}) == len(positions) == i and legal(positions):
                answer = i
    return answer


if __name__=="__main__":
    length = 10**14
    count = 0
    for t in (1,2):
        quotas = {length+t+i: 1+(i%3==0) for i in range(9)}
        gadgets,old,_ = planted(length,quotas,t)
        assert len(old) == 2*sum(quotas.values())
        for B in independent_subsets(list(quotas)):
            if any(y+t in B for y in B):
                continue
            for i,(y,pair) in enumerate(gadgets):
                x,z = pair
                assert brute_gadget(pair,B,t)==2-(y in B)
                if y in B:
                    assert separated({x+t},B) and separated({z},B)
                for _,other in gadgets[:i]:
                    assert separated({a+e for a in pair for e in (0,t)},
                                     {a+e for a in other for e in (0,t)})
            count += 1
        print(f"t={t}: {len(gadgets)} disjoint paths on interval length {length}")
    print(f"{count} exact phase-cost comparisons")
