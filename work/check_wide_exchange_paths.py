"""Compare split-terminal flow with the actual physical loss of signed old labels."""
from collections import defaultdict, deque
from functools import lru_cache
from itertools import combinations
from math import isqrt


def conflict(a,b):
    d=abs(a-b)
    return isqrt(d)**2==d


def maximum_independent(points, all_optima=False):
    pts=tuple(sorted(set(points)))
    neighbors=[sum(1<<j for j,y in enumerate(pts) if i!=j and conflict(x,y))
               for i,x in enumerate(pts)]
    @lru_cache(None)
    def size(mask):
        if not mask:return 0
        bit=mask & -mask
        rest=mask ^ bit
        return max(size(rest),1+size(rest & ~neighbors[bit.bit_length()-1]))
    full=(1<<len(pts))-1
    if not all_optima:return size(full)
    def options(mask):
        if not mask:
            yield ()
            return
        bit=mask & -mask
        rest=mask^bit
        i=bit.bit_length()-1
        keeprest=rest & ~neighbors[i]
        if size(rest)==size(mask):
            yield from options(rest)
        if 1+size(keeprest)==size(mask):
            for suffix in options(keeprest):yield (pts[i],)+suffix
    return options(full)


def network(old,B,deleted=frozenset(),protected=frozenset()):
    move=[x for x in old if any(conflict(x,y) for y in B)]
    stay=[x for x in old if x not in move]
    source,sink=("source",0),("sink",0)
    edges=defaultdict(dict)
    big=len(old)+1
    def arc(x,y,cap):
        edges[x][y]=cap
        edges[y].setdefault(x,0)
    for x in move:
        arc(("in",x),("out",x),1)
    for s in stay:
        if s in deleted:
            continue
        cost=big if s in protected else 1
        arc(source,("left",s),cost)
        arc(("right",s),sink,cost)
        for x in move:
            if conflict(s,x-2):arc(("left",s),("in",x),big)
            if conflict(x+2,s):arc(("out",x),("right",s),big)
    for x in move:
        for y in move:
            if x!=y and conflict(x+2,y-2):
                arc(("out",x),("in",y),big)
    flow=0
    while True:
        prev={source:None}
        queue=deque([source])
        while queue and sink not in prev:
            v=queue.popleft()
            for w,c in edges[v].items():
                if c and w not in prev:
                    queue.append(w)
                    prev[w]=v
        if sink not in prev:return flow
        v=sink
        while v!=source:
            u=prev[v]
            edges[u][v]-=1
            edges[v][u]=edges[v].get(u,0)+1
            v=u
        flow+=1


def losses(old,B):
    move={x for x in old if any(conflict(x,y) for y in B)}
    stay=set(old)-move
    moved_states={x+h for x in move for h in (-2,2)}
    relaxed=stay|moved_states
    original=stay|(moved_states-set(old))
    assert original==relaxed
    assert all(not conflict(x,y) for x in relaxed for y in B)
    tau=len(old)-maximum_independent(relaxed)
    dual={s for s in stay if any(conflict(x-2,s) for x in move)
          and any(conflict(x+2,s) for x in move)}
    exact=min(k+network(old,B,set(deleted),dual-set(deleted))
              for k in range(len(dual)+1) for deleted in combinations(dual,k))
    return tau,network(old,B),exact


if __name__=="__main__":
    count=0
    two=None
    for L in range(3,24):
        for A in maximum_independent(range(2,L+2),True):
            for H in (6,12,18,24):
                for b in range(4):
                    J=[y for y in range(L+4,L+4+H) if y%4==b]
                    for B in maximum_independent(J,True):
                        vals=losses(A,B)
                        tau,F,exact=vals
                        assert tau<=F<=2*tau and tau==exact
                        if not two and tau and F==2*tau:
                            two=(L,H,A,B,vals)
                        count+=1
    print("exact inputs",count,"exact-cut identities passed; tight factor",two)
