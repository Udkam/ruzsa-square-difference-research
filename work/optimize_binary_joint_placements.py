"""Optimize all placements within one binary row simultaneously.

The child windows and orientations are fixed during each concave optimization.
A changed policy is checked with exact rational endpoint inequalities.
"""
import argparse
from copy import deepcopy
from fractions import Fraction as F
from itertools import product
import json
import math
from pathlib import Path
import numpy as np
from scipy.optimize import linprog, minimize
from search_binary_window_substitutions import load_data, profile, check, windows, image


def constraints(parent, choices, shapes):
    n = len(choices)
    coeff, rhs, endpoints = [], [], {}
    for j, (r, child, sw, rf) in enumerate(choices):
        for parity, w in enumerate(image(shapes[child],sw,rf)):
            if w is None:
                continue
            outer = parent[r % 2]
            if outer is None:
                return None
            k = r + 4*parity
            endpoints[k] = (j, w)
            for direction, bound, end in ((1, outer[1], w[1]), (-1, -outer[0], w[0])):
                row = [F(0)]*(2*n)
                row[j] = direction*end
                row[n+j] = direction
                coeff.append(row)
                rhs.append(bound)
    if len(endpoints) == 8:
        return None
    for k,(j,w) in endpoints.items():
        if (k+1) % 8 not in endpoints:
            continue
        i,v = endpoints[(k+1)%8]
        row = [F(0)]*(2*n)
        row[j] += w[1]
        row[i] -= v[0]
        row[n+j] += 1
        row[n+i] -= 1
        coeff.append(row)
        rhs.append(F(0))
    return coeff, rhs


def initial(A, b, n):
    # Maximize the minimum scale. The exact window geometry bounds every scale.
    G = np.zeros((len(b)+n, 2*n+1))
    G[:len(b),:-1] = A
    G[len(b):,:n] = -np.eye(n)
    G[len(b):,-1] = 1
    f = np.zeros(2*n+1)
    f[-1] = -1
    opt = linprog(f, A_ub=G, b_ub=np.r_[b,np.zeros(n)],
                  bounds=[(0,None)]*n + [(None,None)]*n + [(0,None)],method="highs")
    if not opt.success or opt.x[-1] < 1e-7:
        return None
    return opt.x[:-1]


def optimize(parent, choices, shapes, f, v):
    data = constraints(parent, choices, shapes)
    if data is None: return None
    n = len(choices)
    A, b = np.array(data[0],dtype=float), np.array(data[1],dtype=float)
    start = initial(A,b,n)
    if start is None: return None
    W = np.array([v[j] for _,j,_,_ in choices])
    def obj(x):
        return -np.dot(W,np.maximum(x[:n],1e-14)**f)
    def jac(x):
        return np.r_[-f*W*np.maximum(x[:n],1e-14)**(f-1),np.zeros(n)]
    result=minimize(obj,start,jac=jac,method="SLSQP",bounds=[(1e-14,None)]*n+[(None,None)]*n,
        constraints=[dict(type="ineq",fun=lambda x:b-A@x,jac=lambda x:-A)],
        options=dict(ftol=3e-12,maxiter=70))
    if np.max(A@result.x-b)>1e-7: return None
    return -obj(result.x),result.x,data


def solve_square(rows, rhs):
    n = len(rows)
    M = [[F(a) for a in row]+[F(b)] for row,b in zip(rows,rhs)]
    for i in range(n):
        p = next((j for j in range(i,n) if M[j][i]),None)
        if p is None: return None
        M[i],M[p]=M[p],M[i]
        inv=M[i][i]
        M[i]=[x/inv for x in M[i]]
        for j in range(n):
            if j!=i and M[j][i]:
                a=M[j][i]
                M[j]=[v-a*w for v,w in zip(M[j],M[i])]
    return [M[i][-1] for i in range(n)]


def exact_placement(result, choices):
    _,x,(A,b)=result
    m=len(x)
    # Solve active geometric equalities first and pin the remaining degrees
    # of freedom at rational approximations to the continuous optimum.
    _A=np.array(A,dtype=float)
    slacks=np.asarray(b,dtype=float)-_A@x
    extras=[[int(i==j) for i in range(m)] for j in range(m)]
    for tolerance in [1e-6,1e-8,1e-9,1e-11]:
        order=[i for i in np.argsort(np.abs(slacks)) if abs(slacks[i])<tolerance]
        selected=[]
        equations=[]
        values=[]
        for row, target in [(A[i],b[i]) for i in order] + [
                (row,F(float(x[i])).limit_denominator(10**8)) for i,row in enumerate(extras)]:
            arr=np.asarray(row,dtype=float)
            if np.linalg.matrix_rank(np.array(selected+[arr]),tol=1e-10)>len(selected):
                selected.append(arr)
                equations.append(row)
                values.append(target)
                if len(selected)==m: break
        z=solve_square(equations,values)
        if z is None or min(z[:m//2])<=0: continue
        if any(sum(a*y for a,y in zip(row,z))>val for row,val in zip(A,b)): continue
        def rat(y): return [y.numerator,y.denominator]
        return [dict(r=r,child=j,swap=sw,reflect=rf,scale=rat(z[i]),shift=rat(z[m//2+i]))
                for i,(r,j,sw,rf) in enumerate(choices)]
    return None


def improve(states,f,npasses,ids,substitute,out):
    shapes=[windows(s) for s in states]
    all_patterns={}
    for j,w in enumerate(shapes):
        for sw,rf in product(range(2),repeat=2):
            all_patterns.setdefault(tuple(image(w,sw,rf)),(j,sw,rf))
    for t in range(npasses):
        rho,v=profile(states,f)
        print(f"pass {t}, rho={rho:.12f}",flush=True)
        changed=0
        for i in ids:
            st=states[i]
            current=[(b["r"],b["child"],b["swap"],b["reflect"]) for b in st["branches"]]
            before=sum(v[b["child"]]*float(F(*b["scale"]))**f for b in st["branches"])
            best=before
            policy=None
            for ix in range(-1,len(current) if substitute else 0):
                for cand in ([None] if ix<0 else all_patterns.values()):
                    row=current.copy()
                    if ix>=0: row[ix]=(current[ix][0],*cand)
                    res=optimize(shapes[i],row,shapes,f,v)
                    if res is None or res[0] <= best+1e-9: continue
                    cand_br=exact_placement(res,row)
                    if cand_br is None: continue
                    value=sum(v[b["child"]]*float(F(*b["scale"]))**f for b in cand_br)
                    if value>best+1e-9:
                        best=value
                        policy=cand_br
            if policy:
                st["branches"]=policy
                changed+=1
                print(f"row {i}: +{best-before:.9g}",flush=True)
        check(states)
        print(f"after pass rho={profile(states,f)[0]:.12f}, changed={changed}",flush=True)
        if out:
            out.write_text(json.dumps(states,separators=(",",":")),encoding="utf-8")
        if not changed: break


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("source",type=Path)
    ap.add_argument("--output",type=Path)
    ap.add_argument("--f",type=float,default=.15492479)
    ap.add_argument("--rounds",type=int,default=1)
    ap.add_argument("--states")
    ap.add_argument("--substitute",action="store_true")
    args=ap.parse_args()
    ss=(load_data(args.source)["states"] if args.source.suffix==".tex" else
        json.loads(args.source.read_text(encoding="utf-8")))
    ids=range(len(ss)) if not args.states else map(int,args.states.split(","))
    improve(ss,args.f,args.rounds,list(ids),args.substitute,args.output)
