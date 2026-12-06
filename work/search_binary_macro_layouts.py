"""Search one- and two-leaf changes with joint continuous refitting of each macro-row."""
import argparse
from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
from optimize_binary_joint_placements import initial
from optimize_binary_macro_placements import leaves,polytope,recover,matrix_profile
from search_binary_window_substitutions import load_data,profile,windows,image


def solve_row(states,i,depth,desc,f,v):
    data=polytope(states,i,depth,desc)
    if data is None: return None
    _,_,A,b=data
    Af=np.asarray(A,dtype=float); bf=np.asarray(b,dtype=float)
    n=len(desc); x0=initial(Af,bf,n)
    if x0 is None: return None
    W=np.array([v[j] for j,_,_,_,_ in desc])
    def obj(x): return -np.dot(W,np.maximum(x[:n],1e-14)**f)
    def jac(x): return np.r_[-f*W*np.maximum(x[:n],1e-14)**(f-1),np.zeros(n)]
    res=minimize(obj,x0,jac=jac,method='SLSQP',bounds=[(1e-12,None)]*n+[(None,None)]*n,
        constraints=[dict(type='ineq',fun=lambda x:bf-Af@x,jac=lambda x:-Af)],
        options=dict(ftol=1e-10,maxiter=90))
    if max(Af@res.x-bf)>1e-7: return None
    return -res.fun, res.x,Af,bf,A,b


def improve_macro(states,f,out,rows,pool,changes,depth,search_double=False):
    _,v=profile(states,f)
    base=4**depth
    orig=[leaves(states,i,depth) for i in range(len(states))]
    witness=[]
    for i,desc in enumerate(orig):
        n=len(desc)
        z=[abs(s) for _,_,_,_,s in desc]+[t+(s if s<0 else 0) for _,_,_,t,s in desc]
        best=sum(v[j]*float(z[k])**f for k,(j,_,_,_,_) in enumerate(desc))
        initial_best=best
        if i in rows:
            for pass_no in range(changes):
                changed=None
                exact=None
                lookup={x[1]%base:k for k,x in enumerate(desc)}
                for r in range(base):
                    if windows(states[i])[r%2] is None: continue
                    old=[e for e in desc if e[1]%base!=r]
                    count=0
                    for j,sw,rf in product(pool,range(2),range(2)):
                        ss=windows(states[j])
                        if sum(q is not None for q in ss)==1 and rf: continue
                        if rf and all(w is None or w==(0,1) for w in ss): continue
                        e=(j,r+base*sw,(-1 if rf else 1)*base,F(0),F(1))
                        if r in lookup and tuple(desc[lookup[r]][:3])==e[:3]: continue
                        candidate=old+[e]
                        res=solve_row(states,i,depth,candidate,f,v)
                        if res is None or res[0] <= best+2e-8: continue
                        point=recover(res[1],res[2],res[3],res[4],res[5])
                        if point is None: continue
                        value=sum(v[typ]*float(point[k])**f for k,(typ,_,_,_,_) in enumerate(candidate))
                        if value>best+2e-8:
                            best=value;changed=candidate;exact=point
                    if changed is not None and pass_no==0:
                        pass
                if changed is None: break
                desc,z=changed,exact
                print(f"state={i} pass={pass_no} gain={best-initial_best:.9g}",flush=True)
            print(f"done state={i} gain={best-initial_best:.9g}",flush=True)
        n=len(desc)
        witness.append([[j,off,sl,*F(z[k]).as_integer_ratio(),*F(z[n+k]).as_integer_ratio()]
                        for k,(j,off,sl,_,_) in enumerate(desc)])
        if out:
            out.write_text(json.dumps(witness,separators=(",",":")),encoding="utf-8")
    matrows=[[(j,F(a,b)) for j,_,_,a,b,_,_ in row] for row in witness]
    mg=matrix_profile(matrows,f)
    print(f"spectral={mg:.15f} per digit={mg**(1/depth):.15f}",flush=True)


if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("source",type=Path);ap.add_argument("--out",type=Path)
    ap.add_argument("--rows",default="1,19,23");ap.add_argument("--pool",default="0,1,2,3,5,6,7,11,19,23")
    ap.add_argument("--rounds",type=int,default=2);ap.add_argument("--depth",type=int,default=2)
    ap.add_argument("--f",type=float,default=.15492479);a=ap.parse_args()
    states=load_data(a.source)["states"] if a.source.suffix==".tex" else json.loads(a.source.read_text(encoding="utf-8"))
    improve_macro(states,a.f,a.out,list(map(int,a.rows.split(","))),list(map(int,a.pool.split(","))),a.rounds,a.depth)
