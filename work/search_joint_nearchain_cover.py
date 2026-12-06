"""Find exact one-dimensional interval schedules on two near-transitive Paley subgraphs."""
from itertools import product
from pathlib import Path
from math import log
from random import Random
from time import monotonic
import argparse
import json
import numpy as np
from search_crossed_paley_chains import chains


def near(p,n):
    succ,words=chains(p,n)
    patterns={}
    for w in words:
        if w[:2]!=(0,1):continue
        for x in set(range(p))-set(w):
            for k in range(n+1):
                a=w[:k]+(x,)+w[k:]
                back=tuple((i,j) for i in range(len(a)) for j in range(i+1,len(a)) if succ[a[j]]>>a[i]&1)
                if len(back)<=4:patterns.setdefault(back,a)
    def orientation(a):
        return np.array([[u==v or succ[u]>>v&1 for v in a] for u in a],bool)
    return [(len(b),a,orientation(a)) for b,a in patterns.items()]


def cover(rows,k,active):
    while True:
        cand=active; mask=0; count=0;best=-1;u=-1
        while cand:
            z=cand&-cand; cand^=z; i=z.bit_length()-1; ns=rows[i]&active; deg=ns.bit_count()
            if deg and not mask&z and ns&~mask:
                first=(ns&~mask);mask |= z | (first & -first)
                count+=1
                if count>k:return None
            if deg>best:best,u=deg,i
        if best<=0:return active
        if k<0:return None
        if best>k:
            active ^=1<<u;k-=1;continue
        ret=cover(rows,k-1,active^(1<<u))
        if ret is not None:return ret
        ns=rows[u]&active
        if ns.bit_count()>k:return None
        k-=ns.bit_count();active &=~ns


def search(p,q,tp,tq,budget,out,seconds,seed):
    rng=Random(seed)
    ps=near(p,tp);qs=near(q,tq)
    p0=min(x[0] for x in ps); q0=min(x[0] for x in qs)
    h,w=tp+1,tq+1;n=h*w
    i,j=np.indices((h,w)).reshape(2,-1)
    end=monotonic()+seconds;iters=0
    while monotonic()<end:
        l=rng.choice(ps);r=rng.choice(qs)
        if rng.random()<.72 and (l[0]>p0+1 or r[0]>q0+1):continue
        slope=10**rng.uniform(-1.1,1.1)
        # Vary monotonically within each axis; bit-column misorders are then the only conflicts.
        x=np.cumsum([rng.uniform(.65,1.35) for _ in range(h)])
        y=np.cumsum([rng.uniform(.65,1.35) for _ in range(w)])
        weight=slope*x[i]+y[j]
        direct=l[2][i[:,None],i]&r[2][j[:,None],j]
        bad=direct & (weight[:,None]>weight)
        bad|=bad.T.copy()
        masks=np.packbits(bad,axis=1,bitorder="little")
        rows=[int.from_bytes(a.tobytes(),"little") for a in masks]
        keep=cover(rows,budget,(1<<n)-1);iters+=1
        if keep is None:continue
        pts=sorted((u for u in range(n) if keep>>u&1),key=lambda u: weight[u])
        labels=[next(k for k in range(l[1][i[u]],p*q,p) if k%q==r[1][j[u]]) for u in pts]
        squares={z*z%(p*q) for z in range(p*q)}
        assert not any((a-b)%(p*q) in squares for k,a in enumerate(labels) for b in labels[k+1:])
        output={"p":p,"q":q,"size":len(labels),"word":labels,"attempts":iters}
        out.write_text(json.dumps(output),encoding="utf-8")
        print(output,flush=True)
        return
    print(p,q,"tested",iters,"orders, cover budget",budget,"no result",flush=True)


if __name__=="__main__":
    a=argparse.ArgumentParser();a.add_argument("p",type=int);a.add_argument("q",type=int);a.add_argument("tp",type=int);a.add_argument("tq",type=int)
    a.add_argument("budget",type=int);a.add_argument("output",type=Path);a.add_argument("seconds",type=float);a.add_argument("--seed",type=int,default=3912)
    t=a.parse_args()
    search(t.p,t.q,t.tp,t.tq,t.budget,t.output,t.seconds,t.seed)
