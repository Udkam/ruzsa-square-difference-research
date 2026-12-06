"""Test whether a small tournament can replace part of a largest prime chain."""
import argparse
from functools import lru_cache
from itertools import combinations


def bits(mask):
    while mask:
        x=mask & -mask
        yield x.bit_length()-1
        mask-=x


def prime_graph(p):
    qr = {i*i%p for i in range(1,p)}
    return [sum(1<<y for y in range(p) if (y-x)%p in qr) for x in range(p)]


def longest(mask,adj):
    @lru_cache(None)
    def solve(c):
        best = ()
        for x in bits(c):
            rem=c & adj[x]
            if rem.bit_count() >= len(best):
                rest=solve(rem)
                if len(rest)+1>len(best):
                    best=(x,)+rest
        return best
    return solve(mask)


def evaluate(p, t, limit):
    adj=prime_graph(p)
    full=(1<<p)-1
    best={}
    for rest in combinations(range(2,p),t-2):
        core=(0,1)+rest
        coremask=sum(1<<x for x in core)
        before=after=full^coremask
        for x in core:
            after &= adj[x]
            before &= ~adj[x]
        if (before|after).bit_count() < limit:
            continue
        local_alpha=len(longest(coremask,adj))
        if local_alpha==t:
            continue
        # Canonical index-free tournament signature for up to five vertices.
        from itertools import permutations
        sig=min(sum((((adj[x]>>y)&1)<<k) for k,(x,y) in enumerate(combinations(perm,2))) for perm in permutations(core))
        signature=local_alpha,sig
        local_adj={x: (adj[x] if not (after>>x)&1 else adj[x]&~before) for x in bits(before|after)}
        outer=longest(before|after,local_adj)
        if len(outer)>best.get(signature,(-1,None,None))[0]:
            best[signature]=(len(outer),core,outer)
    print(p,t,best,flush=True)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument("prime",type=int,nargs="+")
    ap.add_argument("--size",type=int,default=3)
    ap.add_argument("--min-outer",type=int,default=0)
    args=ap.parse_args()
    for p in args.prime:
        evaluate(p,args.size,args.min_outer)
