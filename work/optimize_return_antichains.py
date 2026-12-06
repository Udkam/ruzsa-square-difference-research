"""Antichain reallocation and tangent upper bounds on a binary return-word dictionary."""
import argparse
from collections import defaultdict, deque
from fractions import Fraction as F
import json
from math import ceil
from pathlib import Path
import sys
import numpy as np
from optimize_binary_return_words import graph_for, first_returns, normalize, load_data
from interval_moment_dual import maximum_antichain, cover_edges
from verify_interval_repacking import power_lower, power_upper, SCALE


def order(leaves):
    G=graph_for(leaves);n=len(G);ind=[0]*n
    for a in G:
        for j in a:ind[j]+=1
    queue=deque(i for i in range(n) if not ind[i]);top=[]
    while queue:
        i=queue.popleft();top.append(i)
        for j in G[i]:
            ind[j]-=1
            if not ind[j]:queue.append(j)
    assert len(top)==n
    pos={v:i for i,v in enumerate(top)};masks=[0]*n
    for i in top:
        for j in G[i]:masks[pos[j]] |= 1<<pos[i]
    covers,anc=cover_edges(masks)
    return [leaves[i] for i in top],covers,anc


def pack(nums,den,covers,extend):
    starts=[0]*len(nums); nxt=[[] for _ in nums]
    for i,j in sorted(covers):
        starts[j]=max(starts[j],starts[i]+nums[i])
        nxt[i].append(j)
    if extend:
        nums[:]=[min([den]+[starts[j] for j in nxt[i]])-s for i,s in enumerate(starts)]
    assert min(nums)>0 and max(a+b for a,b in zip(starts,nums))<=den
    return starts


def compute_bounds(nums,den,f,g,kvec,covers,anc):
    cap=10**13
    upper_base=power_upper(F(1,4),g)
    lower_base=F(power_lower(F(1,4),g),SCALE)
    ds=[];lo=0
    for n,k in zip(nums,kvec):
        w=F(n,den)
        lo+=2*lower_base**(k+1)*(F(power_lower(w,f/32),SCALE)**32)
        small=F(power_lower(w,(1-f)/32),SCALE)
        ds.append(ceil(cap*2*upper_base**(k+1)/small**32))
    flow,ac=maximum_antichain(ds,covers,anc)
    hi=(1-f)*sum(a*F(n,den) for n,a in zip(nums,ds))/cap+f*F(sum(ds)-flow,cap)
    return lo,hi,ac


def move(nums,den,kvec,f,g,covers,anc,rounds,steps):
    initial=pack(nums,den,covers,True)
    taps=defaultdict(list)
    for i,(s,n) in enumerate(zip(initial,nums)):
        taps[s].append(i);taps[s+n].append(i)
    active=set();prev=0;dist=defaultdict(int)
    for t in sorted(set(taps)|{den}):
        if t>prev:dist[tuple(sorted(active))]+=t-prev
        active.symmetric_difference_update(taps[t]);prev=t
    atoms=list(dist);mass=[dist[a] for a in atoms]
    weights=np.asarray([2*4**(-float(g)*(k+1)) for k in kvec])
    def getmat():
        A=np.zeros((len(atoms),len(nums)))
        for i,row in enumerate(atoms):A[i,list(row)]=1
        return A
    for rnd in range(rounds+1):
        lo,hi,ac=compute_bounds(nums,den,f,g,kvec,covers,anc)
        print(f"pass {rnd}: {float(lo):.14f} <= optimum <= {float(hi):.14f}",flush=True)
        if rnd==rounds:break
        a=tuple(ac)
        if a not in dist:
            dist[a]=0;atoms.append(a);mass.append(0)
        A=getmat()
        w=np.array([x/den for x in nums])
        fp=float(f)-1
        for step in range(steps):
            grad=weights*w**fp
            score=A@grad
            low=int(np.argmin(np.where(np.array(mass,dtype=object)>0,score,np.inf)))
            high=int(np.argmax(score))
            if score[high]-score[low]<1e-12:break
            direction=A[high]-A[low];ix=np.flatnonzero(direction)
            p=direction[ix];z=w[ix];wt=weights[ix]
            limit=mass[low]
            for j in ix:
                if direction[j]<0:limit=min(limit,nums[j]-1)
            if limit<=0:break
            bound=limit/den
            def slope(t):
                return np.dot(wt*p,np.maximum(z+t*p,1e-40)**fp)
            if slope(bound)>=0: transfer=limit
            else:
                left=0.;right=bound
                for _ in range(55):
                    mid=(left+right)/2
                    if slope(mid)>=0:left=mid
                    else:right=mid
                transfer=min(limit,max(1,int(den*(left+right)/2)))
            for j in ix:
                nums[j]+=int(direction[j])*transfer
                w[j]=nums[j]/den
            mass[low]-=transfer;mass[high]+=transfer
    return pack(nums,den,covers,False)


if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("source",type=Path);ap.add_argument("--depth",type=int,default=23)
    ap.add_argument("--input",type=Path);ap.add_argument("--out",type=Path)
    ap.add_argument("--f",default="0.15492478891693");ap.add_argument("--gamma",default="0.758075833")
    ap.add_argument("--rounds",type=int,default=6);ap.add_argument("--steps",type=int,default=500)
    a=ap.parse_args();ss=load_data(a.source)["states"] if a.source.suffix==".tex" else json.loads(a.source.read_text(encoding="utf-8"))
    normalize(ss);base,om=first_returns(ss,a.depth)
    if a.input:
        values={(k,r):F(c,d) for k,r,_,_,c,d in json.loads(a.input.read_text(encoding="utf-8"))}
        base=[(k,r,t,values[k,r]) for k,r,t,w in base]
    leaves,covers,anc=order(base)
    den=10**32;nums=[int(w*den) for _,_,_,w in leaves]
    f=F(a.f);g=F(a.gamma)
    starts=move(nums,den,[k for k,_,_,_ in leaves],f,g,covers,anc,a.rounds,a.steps)
    if a.out:
        a.out.write_text(json.dumps([[k,r,*F(t,den).as_integer_ratio(),*F(w,den).as_integer_ratio()] for (k,r,_,_),t,w in zip(leaves,starts,nums)],separators=(",",":")),encoding="utf-8")
