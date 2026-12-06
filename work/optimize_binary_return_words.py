"""Continuous return-word packing for the binary interval component."""
import argparse
from collections import deque
from fractions import Fraction as F
from pathlib import Path
import json
import numpy as np
from scipy.optimize import minimize
from optimize_binary_macro_placements import reduction
from optimize_binary_policy_geometry import normalize
from search_binary_window_substitutions import load_data, windows


def first_returns(states, maxdepth):
    result=[]; omitted=[]
    def step(i,k,offset,slope,t,s):
        W=windows(states[i])
        if W.count(None)==1:
            parity=next(p for p,w in enumerate(W) if w)
            assert W[parity]==(0,1)
            result.append((k,(offset+slope*parity)%(2*4**k), min(t,t+s),abs(s)))
            return
        if k==maxdepth:
            omitted.append((i,k))
            return
        for b in states[i]['branches']:
            u=F(*b['scale']); shift=F(*b['shift']);sgn=-1 if b['reflect'] else 1
            step(b['child'],k+1,offset+slope*(b['r']+4*b['swap']),slope*4*sgn,
                 t+s*(shift+(u if sgn<0 else 0)),s*u*sgn)
    step(1,0,0,1,F(0),F(1))
    return result,omitted


def is_square_tag(delta, k):
    m=(delta % (2*4**k))
    assert m%(4**k) != 0
    val=(m&-m).bit_length()-1
    return val%2==0 and (m>>val)%8==1


def graph_for(leaves):
    n=len(leaves)
    G=[set() for _ in range(n)]
    for i,(k,tag,_,_) in enumerate(leaves):
        for j,(l,z,_,_) in enumerate(leaves):
            if i!=j and is_square_tag(z-tag,min(k,l)): G[i].add(j)
    return G


def schedule_widths(widths, edges):
    n=len(widths)
    targets=[[] for _ in widths];indeg=[0]*n
    for a,b in edges: targets[a].append(b);indeg[b]+=1
    q=deque(i for i in range(n) if not indeg[i]);start=[F(0)]*n;ct=0
    while q:
        a=q.popleft();ct+=1
        for b in targets[a]:
            start[b]=max(start[b],start[a]+widths[a]);indeg[b]-=1
            if not indeg[b]:q.append(b)
    assert ct==n
    return start,max(t+w for t,w in zip(start,widths))


def optimize(leaves,f,gamma):
    G=graph_for(leaves);edges=reduction(G);n=len(leaves)
    weights=np.array([2*4**(-gamma*(k+1)) for k,_,_,_ in leaves])
    # Every maximal chain has total length at most one; interval endpoints
    # encode all these inequalities with only the covering edges.
    t0=np.array([float(t) for _,_,t,_ in leaves]);w0=np.array([float(w) for _,_,_,w in leaves])
    A=np.zeros((len(edges)+n,2*n));rhs=np.r_[np.zeros(len(edges)),np.ones(n)]
    for z,(i,j) in enumerate(edges):
        A[z,i]=1;A[z,n+i]=1;A[z,n+j]=-1
    for i in range(n):A[len(edges)+i,i]=1;A[len(edges)+i,n+i]=1
    def fun(x):return -np.dot(weights,np.maximum(x[:n],1e-35)**f)
    def jac(x):return np.r_[-f*weights*np.maximum(x[:n],1e-35)**(f-1),np.zeros(n)]
    start=np.r_[w0,t0]
    opt=minimize(fun,start,jac=jac,method='SLSQP',bounds=[(1e-30,1)]*n+[(0.,1)]*n,
        constraints=[dict(type='ineq',fun=lambda x:rhs-A@x,jac=lambda x:-A)],
        options=dict(ftol=5e-14,maxiter=100))
    widths=[max(F(1,10**29),F(float(v)).limit_denominator(10**20)) for v in opt.x[:n]]
    shifts,L=schedule_widths(widths,edges)
    solved=[(k,tag,t/L,w/L) for (k,tag,_,_),t,w in zip(leaves,shifts,widths)]
    val=sum(2*4**(-gamma*(k+1))*float(w)**f for k,_,_,w in solved)
    return solved,val,-fun(start),len(edges),opt.message


def run(states,f,gamma,depth,out):
    normalize(states)
    leaves,omitted=first_returns(states,depth)
    solved,val,base,ne,reason=optimize(leaves,f,gamma)
    print(f"depth {depth}, returns {len(leaves)}, omitted {omitted}, covers {ne}, "
          f"factor {base:.14f} -> {val:.14f}, status {reason}")
    if out:out.write_text(json.dumps([[k,z,*s.as_integer_ratio(),*w.as_integer_ratio()]
                                      for k,z,s,w in solved],separators=(",",":")),encoding="utf-8")


if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("source",type=Path);ap.add_argument("--depth",type=int,default=15)
    ap.add_argument("--f",type=float,default=.15492478891693);ap.add_argument("--gamma",type=float,default=.758075833)
    ap.add_argument("--out",type=Path);a=ap.parse_args()
    states=load_data(a.source)["states"] if a.source.suffix==".tex" else json.loads(a.source.read_text(encoding="utf-8"))
    run(states,a.f,a.gamma,a.depth,a.out)
