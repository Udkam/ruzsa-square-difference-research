"""Bounded search for acyclic alphabets allowing independent states in both prime digits."""
from argparse import ArgumentParser
from math import log
from pathlib import Path
from random import Random
from time import monotonic
import json


def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def relations(m):
    residues = {x*x % m for x in range(m)} - {0}
    return [sum(1 << ((i+r) % m) for r in residues) for i in range(m)]


def extend(word, succ, rng):
    n = len(succ)
    full = (1 << n)-1
    avail = full ^ sum(1 << i for i in word)
    pred = incoming
    while avail:
        left = avail
        viable = []
        for j in range(len(word)+1):
            can = left
            for k in word[j:]:
                can &= ~succ[k]
            if can:
                viable.append((j,can))
            if j < len(word):
                left &= ~pred[word[j]]
        if not viable: break
        if rng.random() < .7:
            j,can = max(viable,key=lambda t: t[1].bit_count() * rng.uniform(.4,1))
        else:
            j,can = rng.choice(viable)
        if can.bit_count() < 12 or rng.random() < .4:
            v = rng.choice(list(bits(can)))
        else:
            candidates = rng.sample(list(bits(can)), 10)
            v = min(candidates,key=lambda c: (can & (pred[c]|succ[c])).bit_count()*rng.uniform(.6,1))
        word.insert(j,v)
        avail ^= 1 << v
    return word


def estimate(word,succ, f):
    # Coherent earliest-to-latest intervals from a feasible unit schedule.
    n=len(word)
    rank=[]; after=[0]*n
    for j,v in enumerate(word):
        rank.append(1+max((rank[k] for k in range(j) if succ[word[k]]>>v&1),default=0))
    H=max(rank)
    for i in range(n-1,-1,-1):
        after[i]=1+max((after[j] for j in range(i+1,n) if succ[word[i]]>>word[j]&1),default=0)
    starts=[(rank[i]-1 + H-after[i])/2 for i in range(n)]
    widths=[(min((starts[j] for j in range(i+1,n) if succ[word[i]]>>word[j]&1),default=H)-starts[i])/H for i in range(n)]
    return sum(w**f for w in widths),H


def search(p,q,t,seconds,where,seed):
    global incoming
    m=p*q
    succ=relations(m)
    incoming=[sum(1<<v for v,s in enumerate(succ) if s>>i&1) for i in range(m)]
    c=2*.758075831865-1
    f=1-c*log(p)/log(t) if t>1 else 0
    rng=Random(seed); best=0; maxlen=0; pool=[]; seen=set(); count=0
    stop=monotonic()+seconds
    while monotonic()<stop:
        if pool and rng.random()<.95:
            parent=rng.choice(pool)[2]
            k=max(1,int(len(parent)*rng.uniform(.04,.6)))
            cut=set(rng.sample(range(len(parent)),k))
            word=[x for i,x in enumerate(parent) if i not in cut]
        else:
            word=[0]
        extend(word,succ,rng)
        key=frozenset(word)
        if key in seen:continue
        seen.add(key);count+=1
        score,h=estimate(word,succ,f)
        if score>best:
            best=score
            data=dict(p=p,q=q,word=word,score=score,ratio=score/m**c,height=h,f=f)
            where.write_text(json.dumps(data),encoding="utf-8")
        maxlen=max(maxlen,len(word));pool.append((score,rng.random(),word));pool.sort(reverse=True)
        if len(pool)>30:pool.pop()
    print(p,q,"best",best,"required",m**c,"ratio",best/m**c,"maxsize",maxlen,"iterations",count,flush=True)


if __name__=="__main__":
    ap=ArgumentParser()
    ap.add_argument("p",type=int);ap.add_argument("q",type=int);ap.add_argument("chain",type=int)
    ap.add_argument("seconds",type=float);ap.add_argument("output",type=Path);ap.add_argument("--seed",type=int,default=3458)
    a=ap.parse_args()
    search(a.p,a.q,a.chain,a.seconds,a.output,a.seed)
