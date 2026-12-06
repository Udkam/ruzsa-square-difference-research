"""Enumerate five-row maximum-cardinality schedules for the primes 5 and 71."""
from collections import defaultdict
from itertools import combinations
from math import log
from pathlib import Path
import json
import argparse
from search_crossed_paley_chains import chains
from search_joint_prime_states import bits


def nine_chain_joins(words,small):
    joins4=defaultdict(list); joins5=defaultdict(list)
    for word in words:
        full=sum(1<<v for v in word)
        for sel in combinations(word,small):
            a=sum(1<<v for v in sel); b=full^a
            joins4[a].append(b);joins5[b].append(a)
    return joins4,joins5


def evaluate(rows,succ,f):
    pts=[(b,y) for b,row in enumerate(rows) for y in bits(row)]
    edges=[sum(1<<j for j,(d,z) in enumerate(pts)
               if j!=i and (d-b)%5 in (0,1,4) and (y==z or succ[y]>>z&1))
            for i,(b,y) in enumerate(pts)]
    full=(1<<len(pts))-1
    todo=full;reverse=[]
    while todo:
        leaf=next((v for v in bits(todo) if not (edges[v]&todo)),None)
        if leaf is None:return None
        reverse.append(leaf);todo^=1<<leaf
    order=reverse[::-1]
    rank=[1]*len(pts)
    for v in order:
        for j in bits(edges[v]):
            rank[j]=max(rank[j],rank[v]+1)
    H=max(rank)
    tail=[1]*len(pts)
    for v in reverse:
        tail[v]=1+max((tail[j] for j in bits(edges[v])),default=0)
    # Twice the starts allows midpoint choices without rounding.
    left=[rank[i]-1+H-tail[i] for i in range(len(pts))]
    right=[min((left[j] for j in bits(edges[i])),default=2*H) for i in range(len(pts))]
    score=sum(((r-l)/(2*H))**f for l,r in zip(left,right))
    return score,H,[(pts[i],left[i],right[i]) for i in order]


def main(q,dest,t,fixed_power,exhaust):
    small=t//2
    succ,allnine=chains(q,t); _,alleight=chains(q,t-1)
    joins4,joins5=nine_chain_joins(allnine,small)
    c=2*.758075831865-1
    f=fixed_power if fixed_power is not None else .02649832380152-(1-c*log(43)/log(7))
    exact=(5*q)**c
    canonical=[w for w in alleight if w[:2]==(0,1)]
    best=0; anchors=0; hits=0;dag=0;high=100
    for w in canonical:
        full=sum(1<<v for v in w)
        for first in combinations(w,small):
            v0=sum(1<<v for v in first);v1=full^v0
            if v0>v1:continue
            anchors+=1
            bymiddle=defaultdict(list)
            for v4 in joins4[v0]:
                for v3 in joins5[v4]:
                    bymiddle[v3].append(v4)
            for v2 in joins4[v1]:
                for v3 in joins5[v2]:
                    for v4 in bymiddle.get(v3,()):
                        hits+=1;rows=(v0,v1,v2,v3,v4)
                        ret=evaluate(rows,succ,f)
                        if not ret:continue
                        dag+=1;score,H,pts=ret;high=min(high,H)
                        if score>best:
                            best=score
                            print("best",q,score,H,"target",exact,"hit",hits,flush=True)
                            dest.write_text(json.dumps(dict(primes=[5,q],points=pts,height=H,f=f,score=score)),encoding='utf-8')
                        if score>exact and not exhaust:
                            print("positive",flush=True);return
    print("finished",q,"anchors",anchors,"closed",hits,"acyclic",dag,"best height",high,"moment",best,"required",exact,flush=True)

if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("q",type=int);ap.add_argument("dest",type=Path)
    ap.add_argument('--length',type=int,default=9)
    ap.add_argument('--power',type=float);ap.add_argument('--exhaust',action='store_true')
    args=ap.parse_args();main(args.q,args.dest,args.length,args.power,args.exhaust)
