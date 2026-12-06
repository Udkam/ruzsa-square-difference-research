"""Exact ordered packing of singleton and cyclic groups in a Paley tournament."""
from functools import lru_cache
from itertools import combinations
from math import ceil
import sys

def best(p, weights=(7,15)):
    squares={x*x%p for x in range(p)}
    succ=[sum(1<<y for y in range(p) if (y-x)%p not in squares) for x in range(p)]
    allset=(1<<p)-1
    def members(mask):
        while mask:
            b=mask&-mask
            yield b.bit_length()-1
            mask-=b
    @lru_cache(None)
    def search(mask):
        if not mask: return 0,()
        w=0
        code=None
        for a in members(mask):
            t,tail=search(mask&succ[a])
            if t+weights[0]>w:
                w,code=t+weights[0],((a,),)+tail
        for a in members(mask):
            higher=mask&~((1<<(a+1))-1)
            for b in members(higher&succ[a]):
                for c in members(higher&succ[b]&~succ[a]):
                    t,tail=search(mask&succ[a]&succ[b]&succ[c])
                    if t+weights[1]>w:
                        w,code=t+weights[1],((a,b,c),)+tail
        return w,code
    # Affine translation fixes the first vertex of the first group.
    w,sub=search(succ[0]); best=(w+weights[0],((0,),)+sub)
    for b in members(succ[0]):
        for c in members(succ[b]&~succ[0]&~1):
            w,sub=search(succ[0]&succ[b]&succ[c])
            cand=(w+weights[1],((0,b,c),)+sub)
            if cand[0]>best[0]:best=cand
    return best,search.cache_info()

if __name__=="__main__":
    print(best(*[int(sys.argv[1]),tuple(map(int,sys.argv[2:]))]),flush=True)
