"""Check coordinated two-point shifts and exterior certificates on integer square graphs."""

from itertools import combinations

from check_two_sided_exterior_trees import edge, independent_subsets, legal


def groups_for(old):
    pending = set(old)
    groups = []
    while pending:
        x = min(pending)
        group = {x} | (pending & {x+2})
        pending.difference_update(group)
        groups.append(frozenset(group))
    return groups


def group_layout(group, outside):
    blocked = {x: next((y for y in sorted(outside) if edge(x,y)),None)
               for x in group}
    moves = [x for x,y in blocked.items() if y is not None]
    if not moves:
        return group,frozenset()
    assert len(moves)==1
    x = moves[0]
    witness = blocked[x]
    if len(group)==1:
        return frozenset({x+2}),frozenset({witness})
    partner = next(iter(group-{x}))
    step = partner-x
    out = x+2*step
    other_witness = next((y for y in sorted(outside) if edge(y,out)),None)
    if other_witness is None:
        return frozenset({partner,out}),frozenset({witness})
    assert other_witness!=witness
    assert ((witness-x)%16,step) in ((4,2),(0,-2))
    return frozenset({x-step,partner}),frozenset({witness,other_witness})


def check(old, outside, length):
    groups = groups_for(old)
    placements = [group_layout(group,outside) for group in groups]
    moved = set().union(*(part for part,_ in placements))
    assert len(moved)==len(old)
    assert all(0<=x<length+4 for x in moved)
    assert all(not edge(x,y) for x in moved for y in outside)
    for group,(part,witnesses) in zip(groups,placements):
        assert group_layout(group,witnesses)[0]==part
        if not legal(part):
            assert len(group)==len(witnesses)==2
    m = 0
    available = set(outside)
    while True:
        alternatives = [group_layout(group,available) for group in groups]
        hit = next(((i,j) for i,(X,_) in enumerate(alternatives)
                    for j,(Y,_) in enumerate(alternatives[:i+1])
                    if any(edge(x,y) for x in X for y in Y)),None)
        if hit is None:
            break
        i,j = hit
        remove = {i,j}
        used = set().union(*(alternatives[k][1] for k in remove))
        assert 1<=len(used)<=4
        available.difference_update(used)
        groups = [g for k,g in enumerate(groups) if k not in remove]
        m += 1
    final = set().union(available, *(part for part,_ in alternatives))
    assert legal(final) and len(final)>=len(old)+len(outside)-8*m


if __name__=="__main__":
    assert group_layout(frozenset({3,5}),frozenset({12})) == (frozenset({5,7}),frozenset({12}))
    assert group_layout(frozenset({5,7}),frozenset({41,73})) == (
        frozenset({3,7}),frozenset({41,73}))
    count = 0
    for length in range(2,14):
        old_choices = list(independent_subsets(list(range(2,length+2))))
        maximum = max(map(len,old_choices))
        for old in (s for s in old_choices if len(s)==maximum):
            for b in range(16):
                exterior = [y for y in range(length+4,length+69) if y%16==b]
                for outside in independent_subsets(exterior):
                    check(old,outside,length)
                    count += 1
    print(f"{count} actual integer exchange and certificate checks")
