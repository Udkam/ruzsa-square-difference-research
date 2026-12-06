"""Search extensions of two full Paley chains by a third cyclic label."""
from functools import cache
from itertools import product
from pathlib import Path
import sys


def chains(p,n):
    res={i*i%p for i in range(1,p)}
    succ=[sum(1<<y for y in range(p) if (y-x)%p in res) for x in range(p)]
    word=[0,1]
    def gen(mask):
        if len(word)==n:
            yield tuple(word);return
        if len(word)+mask.bit_count()<n:return
        tmp=mask
        while tmp:
            v=tmp&-tmp;tmp-=v;i=v.bit_length()-1
            word.append(i);yield from gen(mask&succ[i]);word.pop()
    norm=list(gen(succ[0]&succ[1]))
    print("normal chains",len(norm),flush=True)
    return succ,{tuple((r*i+a)%p for i in w) for r in res for a in range(p) for w in norm}


def extension(p,n):
    succ,words=chains(p,n)
    S={}
    for w in words:
        # First possible successor of 0 in lower row. All later tags are reachable.
        l=next((j for j,v in enumerate(w) if succ[0]>>v&1 or v==0),n)
        suffix=sum(1<<v for v in w[l:])
        S.setdefault(suffix,w)
    print("chains",len(words),"suffixes",len(S),flush=True)
    for suffix,w in sorted(S.items(),key=lambda t:t[0].bit_count()):
        # Paley involution x -> -x interchanges directions, hence reverses a chain.
        for t_norm,ref in S.items():
            # Relevant prefix in the upper row is the negative reflected suffix.
            if suffix.bit_count()+t_norm.bit_count()>p:continue
            ok=True;x=t_norm
            while x and ok:
                b=x&-x;x-=b
                v=(-(b.bit_length()-1))%p
                ok=not (suffix & ~succ[v])
            if ok:
                other=tuple(-v%p for v in reversed(ref))
                print("witness",w,other,"size",2*n+1,"residue",0,flush=True)
                return (w,other)
    print("no pair of maximum chains has such an extension",flush=True)


if __name__=="__main__":extension(int(sys.argv[1]),int(sys.argv[2]))
