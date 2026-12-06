"""Enumerate discrete placements for the binary parity-window recursion."""
import argparse
from functools import lru_cache
from itertools import combinations, product
from math import gcd
from time import monotonic


@lru_cache(None)
def normalize(v,w):
    present=[i for i in (v,w) if i]
    low=min(x[0] for x in present)
    span=max(x[1] for x in present)-low
    raw=[(i[0]-low,i[1]-low) if i else (-1,-1) for i in (v,w)]
    divisor=span
    for l,r in raw:
        if l>=0:
            divisor=gcd(divisor,gcd(l,r))
    size=span//divisor
    raw=[(l//divisor,r//divisor) if l>=0 else (-1,-1) for l,r in raw]
    flipped=[(size-r,size-l) if l>=0 else (-1,-1) for l,r in raw]
    return min(tuple(sorted(raw)),tuple(sorted(flipped))),span


def assignments(den):
    for mask in range(1,255):
        runs=[]
        for i in range(8):
            if (mask>>i)&1 and not ((mask>>((i-1)%8))&1):
                run=[i]
                while (mask>>((run[-1]+1)%8))&1:
                    run.append((run[-1]+1)%8)
                runs.append(run)
        cuts=[list(combinations(range(1,den),len(run)-1)) for run in runs]
        for selected in product(*cuts):
            result=[None]*8
            for run,cut in zip(runs,selected):
                bounds=(0,)+cut+(den,)
                for i,k in enumerate(run):
                    result[k]=(bounds[i],bounds[i+1])
            yield tuple(result)


def build(g):
    keys=set()
    for a in range(g):
        for b in range(a+1,g+1):
            keys.add(normalize((a,b),None)[0])
            for c in range(g):
                for e in range(c+1,g+1):
                    keys.add(normalize((a,b),(c,e))[0])
    keys=sorted(keys)
    index={k:i for i,k in enumerate(keys)}
    by_den={}
    actions=[]
    for key in keys:
        n=max(r for l,r in key)
        scale=g//n; den=scale*n
        w=[(l*scale,r*scale) if l>=0 else None for l,r in key]
        if den not in by_den:
            by_den[den]=list(assignments(den))
        @lru_cache(None)
        def clipped(slot,pi):
            win=w[pi]
            if not slot:
                return None
            if not win:
                return False
            lo=max(slot[0],win[0]); hi=min(slot[1],win[1])
            return (lo,hi) if lo<hi else False
        best={}
        for slots in by_den[den]:
            js=[clipped(slot,k%2) for k,slot in enumerate(slots)]
            if False in js:
                continue
            row=[]
            for i in range(4):
                if js[i] or js[i+4]:
                    ck,span=normalize(js[i],js[i+4])
                    row.append((index[ck],span))
            action=tuple(sorted(row))
            best.setdefault(action,tuple(js))
        actions.append((den,best))
    return keys,actions


def iterate(keys, actions, f):
    start=keys.index(((0,1),(0,1)))
    nums=[1.]*len(keys)
    weights={(s,n):(s/n)**f for n,_ in actions for s in range(1,n+1)}
    rows=[[(tuple((target,weights[s,n]) for target,s in a),a) for a in choices] for n,choices in actions]
    for _ in range(130):
        out=[max(sum(v*nums[i] for i,v in a) for a,_ in alts) for alts in rows]
        scale=(out[start]+nums[start])
        nums=[(v+w)/scale for v,w in zip(out,nums)]
    best=[max(alts,key=lambda ar:sum(v*nums[i] for i,v in ar[0]))[1] for alts in rows]
    ratios=[sum(weights[s,actions[j][0]]*nums[i] for i,s in a)/nums[j] for j,a in enumerate(best)]
    return min(ratios), max(ratios),best,nums


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("grid",type=int,nargs="+")
    ap.add_argument("--f",type=float,default=.15492479)
    args=ap.parse_args()
    for g in args.grid:
        start=monotonic()
        keys,actions=build(g)
        low,high,policy,vec=iterate(keys,actions,args.f)
        print(f"grid={g} states={len(keys)} actions={sum(len(a) for _,a in actions)} "
              f"rho={low:.12f}..{high:.12f} elapsed={monotonic()-start:.1f}",flush=True)
