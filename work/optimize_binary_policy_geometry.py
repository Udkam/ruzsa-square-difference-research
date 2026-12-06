"""Continuous joint geometry and Perron-vector optimization of the whole binary policy."""
import argparse
from copy import deepcopy
from fractions import Fraction as F
from math import lcm
import json
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
from optimize_binary_joint_placements import optimize,exact_placement
from search_binary_window_substitutions import load_data,check,profile,windows


def rewrite_windows(state,w):
    den=lcm(*(x.denominator for pair in w if pair for x in pair))
    state['windows']=[y for pair in w for y in ([-1,-1] if pair is None else [int(x*den) for x in pair])]+[den]


def normalize(states):
    units=[]
    for s in states:
        shape=windows(s)
        amin=min(w[0] for w in shape if w)
        length=max(w[1] for w in shape if w)-amin
        units.append((amin,length))
        rewrite_windows(s,[None if p is None else [(z-amin)/length for z in p] for p in shape])
    for i,s in enumerate(states):
        a,w=units[i]
        for b in s['branches']:
            c,l=units[b['child']]
            old=F(*b['scale']);t=F(*b['shift'])
            b['scale']=list((old*l/w).as_integer_ratio())
            b['shift']=list(((t+old*(1-c-l if b['reflect'] else c)-a)/w).as_integer_ratio())
    check(states)


def optimize_policy(states,f,out,rounds):
    normalize(states)
    rho,v=profile(states,f)
    x=[];bounds=[]
    def add(value,limits):
        index=len(x);x.append(float(value));bounds.append(limits);return index
    rindex=add(rho,(2.7,3.1))
    values=[add(a,(a*.8,a*1.2) if i!=1 else (1.,1.)) for i,a in enumerate(v)]
    shapes=[]
    for i,s in enumerate(states):
        w=windows(s);active=[(j,k) for j in (0,1) if w[j] for k in (0,1)]
        bottom=next((j,k) for j,k in active if not k and w[j][k]==0)
        top=next((j,k) for j,k in active if k and w[j][k]==1)
        def cut(j,k):
            a=w[j][k]
            return add(a,(float(a),float(a)) if (j,k) in [bottom,top] or i==1 else (0.,1.))
        shapes.append([None if z is None else [cut(j,k) for k in (0,1)] for j,z in enumerate(w)])
    branch_par=[];tags=[]
    for i,s in enumerate(states):
        pp=[];jj={}
        for b in s['branches']:
            child=b['child'];r=b['r'];reflect=b['reflect'];swap=b['swap']
            u=add(F(*b['scale']),(1e-7,12));t=add(F(*b['shift']),(-12,1))
            pp.append((u,t,child))
            for parity,z in enumerate(shapes[child]):
                if z is None: continue
                parent=shapes[i][r%2]
                key=r+4*(parity^swap)
                jj[key]=[(u,t,z[k^reflect],-1 if reflect else 1, int(reflect)) for k in (0,1)]
        branch_par.append(pp); tags.append(jj)
    # Sparse polynomial rows: a coefficient and up to two variable indices.
    poly=[]
    for i,s in enumerate(states):
        rowtag=tags[i]
        def tagterms(tag, sign):
            u,t,b,coeff,off=tag
            return [(sign,t), (sign*off,u),(sign*coeff,u,b)]
        for k,j in rowtag.items():
            parent=shapes[i][k%2]
            poly.append(tagterms(j[0],1)+[(-1,parent[0])])
            poly.append([(1,parent[1])]+tagterms(j[1],-1))
            if (k+1)%8 in rowtag:
                poly.append(tagterms(rowtag[(k+1)%8][0],1)+tagterms(j[1],-1))
    for shape in shapes:
        for p in shape:
            if p: poly.append([(1,p[1]),(-1,p[0])])
    n=len(x);k0=len(poly);ks=k0+len(states)
    mono=[];quad=[]
    for j,row in enumerate(poly):
        for a in row:
            if not a[0]: continue
            (mono if len(a)==2 else quad).append((j,*a))
    mr,mc,mi=np.array(mono).T;qr,qc,qi,qj=np.array(quad).T
    lp=np.zeros((ks,n));np.add.at(lp,(mr,mi),mc)
    ii=np.arange(len(states));vi=np.array(values)
    tr=[];us=[];vc=[]
    for i,p in enumerate(branch_par):
        for u,t,ch in p:
            tr.append(k0+i);us.append(u);vc.append(values[ch])
    tr,us,vc=map(np.array,(tr,us,vc))
    def constraints(z):
        res=lp@z
        np.add.at(res,qr,qc*z[qi]*z[qj])
        np.add.at(res,tr,z[us]**f*z[vc])
        res[k0:]-=z[rindex]*z[vi]
        return res
    def jac(z):
        mat=lp.copy()
        np.add.at(mat,(qr,qi),qc*z[qj]);np.add.at(mat,(qr,qj),qc*z[qi])
        np.add.at(mat,(tr,us),f*z[us]**(f-1)*z[vc]);np.add.at(mat,(tr,vc),z[us]**f)
        mat[k0:,rindex]-=z[vi];mat[k0+ii,vi]-=z[rindex]
        return mat
    direction=np.array([-1.]+[0.]*(n-1))
    opt=minimize(lambda z:-z[0],np.array(x),jac=lambda z:direction,method='SLSQP',
        bounds=bounds,constraints=[dict(type='ineq',fun=constraints,jac=jac)],
        options=dict(ftol=1e-12,maxiter=rounds))
    print(f"global geom status={opt.message}, iterations={opt.nit}, rho {rho:.15f} -> {opt.x[0]:.15f}, min constraint={min(constraints(opt.x)):.4g}",flush=True)
    z=opt.x
    new=deepcopy(states)
    for i,w in enumerate(shapes):
        rewrite_windows(new[i],[None if p is None else [F(round(z[k]*10**11),10**11) for k in p] for p in w])
    shapesnew=[windows(s) for s in new]
    for i,s in enumerate(states):
        choices=[(b['r'],b['child'],b['swap'],b['reflect']) for b in s['branches']]
        sol=optimize(shapesnew[i],choices,shapesnew,f,z[vi])
        if sol is None: print(f"cannot reconstruct state={i}");return
        br=exact_placement(sol,choices)
        if br is None: print(f"cannot rationalize state={i}");return
        new[i]['branches']=br
    check(new)
    print(f"rational geometry rho={profile(new,f)[0]:.15f}",flush=True)
    if out: out.write_text(json.dumps(new,separators=(",",":")),encoding="utf-8")


if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("source",type=Path);ap.add_argument("--output",type=Path)
    ap.add_argument("--rounds",type=int,default=160);ap.add_argument("--f",type=float,default=.15492479)
    a=ap.parse_args()
    ss=load_data(a.source)["states"] if a.source.suffix==".tex" else json.loads(a.source.read_text(encoding="utf-8"))
    optimize_policy(ss,a.f,a.output,a.rounds)
