"""Compute tournament intervals whose optimal chains complete a full Paley chain."""
from search_crossed_paley_chains import chains
from collections import defaultdict


def kernels(p,t):
    succ,words=chains(p,t)
    words=[w for w in words if w[:2]==(0,1)]
    pred=[sum(1<<j for j,a in enumerate(succ) if a>>i&1) for i in range(p)]
    family=defaultdict(set)
    for w in words:
        for i in range(t+1):
            for j in range(i+1,t+1):
                mask=(1<<p)-1
                for v in w[:i]: mask&=succ[v]
                for v in w[j:]: mask&=pred[v]
                group=tuple(v for v in range(p) if mask>>v&1)
                family[j-i].add((group,w[:i],w[j:]))
    return succ,family


if __name__=="__main__":
    import sys
    s,f=kernels(int(sys.argv[1]),int(sys.argv[2]))
    for k in sorted(f):
        a=sorted(f[k],key=lambda e:-len(e[0]));print(k,len(a[0][0]),a[0][0] if len(a[0][0])<=18 else "")

