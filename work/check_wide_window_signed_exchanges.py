"""Exhaust exact signed options after moving only labels blocked by real edges."""

from itertools import product

from check_two_sided_exterior_trees import edge, independent_subsets


def capacity(points):
    return max(map(len, independent_subsets(sorted(points))))


def options(old, exterior, residue=None):
    return [
        tuple(z for z in (x-2,x+2) if z not in old)
        if any(edge(x,y) for y in exterior) or (residue is not None and (residue-x)%4 in (0,1))
        else (x,)
        for x in sorted(old)
    ]


if __name__=="__main__":
    count = 0
    first_strict = None
    for length in range(2,15):
        all_old = list(independent_subsets(list(range(2,length+2))))
        size = max(map(len,all_old))
        for old in (a for a in all_old if len(a)==size):
            for width in (4,8,12):
                for b in range(4):
                    window = [x for x in range(length+4,length+4+width) if x%4==b]
                    choices = list(independent_subsets(window))
                    maximum = max(map(len,choices))
                    for exterior in (e for e in choices if len(e)==maximum):
                        rows = options(old,exterior)
                        assert all(rows)
                        pool = set().union(*map(set,rows))
                        assert len(pool)==sum(map(len,rows))
                        assert all(not edge(x,y) for x in pool for y in exterior)
                        optimum = capacity(pool)
                        assert optimum == max(capacity(filling) for filling in product(*rows))
                        assert capacity(pool|set(exterior)) == len(exterior)+optimum
                        all_modular = capacity(set().union(*map(set,options(old,exterior,b))))
                        if first_strict is None and optimum>all_modular:
                            first_strict = length,width,sorted(old),sorted(exterior),optimum,all_modular
                        count += 1
    assert first_strict is not None
    print(f"{count} exact signed-choice checks")
    print("first strict improvement over moving all potentially conflicting residue classes:",first_strict)
