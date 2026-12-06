"""Joint continuous placement of independently scaled leaves at a binary macrostep."""
import argparse
from fractions import Fraction as F
from pathlib import Path
import json
from collections import deque
import numpy as np
from scipy.optimize import minimize
from optimize_binary_joint_placements import solve_square
from search_binary_window_substitutions import load_data, windows, profile


def leaves(states, root, depth):
    out = []
    def visit(j, left, offset, slope, shift, scale):
        if not left:
            out.append((j, offset, slope, shift, scale))
            return
        for b in states[j]['branches']:
            u = F(*b['scale']); t = F(*b['shift'])
            sign = -1 if b['reflect'] else 1
            visit(b['child'], left-1, offset+slope*(b['r']+4*b['swap']), slope*4*sign,
                  shift+scale*(t+(u if sign<0 else 0)), scale*u*sign)
    visit(root,depth,0,1,F(0),F(1))
    return out


def reduction(graph):
    n=len(graph)
    indeg=[0]*n
    for row in graph:
        for j in row:
            indeg[j]+=1
    queue=deque(i for i,k in enumerate(indeg) if not k)
    top=[]
    while queue:
        i=queue.popleft(); top.append(i)
        for j in graph[i]:
            indeg[j]-=1
            if not indeg[j]: queue.append(j)
    assert len(top)==n
    reach=[set() for _ in graph]
    edges=[]
    pos={i:k for k,i in enumerate(top)}
    for i in reversed(top):
        for j in sorted(graph[i],key=pos.get):
            if j not in reach[i]:
                edges.append((i,j))
                reach[i].add(j)
                reach[i].update(reach[j])
    return edges


def polytope(states, root, depth, desc=None):
    initialized=desc is None
    if initialized: desc=leaves(states,root,depth)
    n=len(desc)
    modulus=2*4**depth
    residue_squares={a*a%modulus for a in range(modulus)}
    shapes=list(map(windows,states)); J=[]
    start=[abs(s) for _,_,_,_,s in desc]+[t+(s if s<0 else 0) for _,_,_,t,s in desc]
    for ix,(child,off,slope,_,_) in enumerate(desc):
        for parity,w in enumerate(shapes[child]):
            if w is None: continue
            k=(off+slope*parity)%modulus
            v=(1-w[1],1-w[0]) if slope<0 else w
            J.append((ix,k,*v))
    graph=[{b for b,(j,k,_,_) in enumerate(J) if j!=i and (k-z)%modulus in residue_squares}
           for i,z,_,_ in J]
    try:
        edges=reduction(graph)
    except AssertionError:
        if initialized: raise
        return None
    A=[]; b=[]
    def blank(): return [0]*(2*n)
    for i,z,l,h in J:
        if shapes[root][z%2] is None:
            if initialized: raise ValueError('slot outside root parity')
            return None
        row=blank();row[i]=-l;row[n+i]=-1; A.append(row);b.append(-shapes[root][z%2][0])
        row=blank();row[i]=h;row[n+i]=1; A.append(row);b.append(shapes[root][z%2][1])
    for a,c in edges:
        i,_,_,h=J[a];j,_,l,_=J[c]
        row=blank();row[i]+=h;row[n+i]+=1;row[j]-=l;row[n+j]-=1; A.append(row);b.append(0)
    if initialized:
        assert all(sum(ai*xi for ai,xi in zip(row,start))<=rhs for row,rhs in zip(A,b))
    return desc,start,A,b


def recover(x,Af,bf,A,b):
    m=len(x); slacks=bf-Af@x
    ident=np.eye(m); entries=np.argsort(abs(slacks))
    for tol in (1e-6,1e-8,1e-10,1e-12):
        keys=list(i for i in entries if abs(slacks[i])<tol)+list(range(len(b),len(b)+m))
        # Incremental Gram-Schmidt for choosing independent exact constraints.
        basis=np.zeros((m,m)); rank=0; equations=[];rhs=[]
        for key in keys:
            row=Af[key] if key<len(b) else ident[key-len(b)]
            v=row.copy()
            if rank:
                Q=basis[:rank]
                v-=Q.T@(Q@v)
                v-=Q.T@(Q@v)
            vn=np.linalg.norm(v)
            if vn<1e-8: continue
            basis[rank]=v/vn
            if key<len(b):
                equations.append(A[key]);rhs.append(b[key])
            else:
                eq=[0]*m;eq[key-len(b)]=1;equations.append(eq)
                rhs.append(F(float(x[key-len(b)])).limit_denominator(10**9))
            rank+=1
            if rank==m: break
        z=solve_square(equations,rhs)
        if z is not None and min(z[:m//2])>0 and all(
                sum(a*y for a,y in zip(row,z))<=target for row,target in zip(A,b)):
            return z
    return None


def matrix_profile(rows,f):
    n=len(rows); M=np.zeros((n,n))
    for i,row in enumerate(rows):
        for j,s in row:
            M[i,j]+=float(s)**f
    eigen=np.linalg.eigvals(M)
    return max(abs(eigen))


def run(states,depth,f,out):
    _,v=profile(states,f)
    baseline=profile(states,f)[0]**depth
    rows=[]; witness=[]
    for i in range(len(states)):
        desc,start,A,b=polytope(states,i,depth); n=len(desc)
        W=np.array([v[j] for j,_,_,_,_ in desc])
        x0=np.array(start,dtype=float); Af=np.array(A,dtype=float); bf=np.array(b,dtype=float)
        def obj(x): return -np.dot(W,np.maximum(x[:n],1e-14)**f)
        def jac(x): return np.r_[-f*W*np.maximum(x[:n],1e-14)**(f-1),np.zeros(n)]
        result=minimize(obj,x0,jac=jac,method='SLSQP',
            constraints=[dict(type='ineq',fun=lambda x:bf-Af@x,jac=lambda x:-Af)],
            bounds=[(1e-12,None)]*n+[(None,None)]*n,options=dict(ftol=2e-12,maxiter=130))
        gain=obj(x0)-obj(result.x)
        z=None if gain<1e-9 else recover(result.x,Af,bf,A,b)
        if z is None: z=start
        rows.append([(j,z[k]) for k,(j,_,_,_,_) in enumerate(desc)])
        witness.append([[j,off,slope,*z[k].as_integer_ratio(),*F(z[n+k]).as_integer_ratio()]
                        for k,(j,off,slope,_,_) in enumerate(desc)])
        print(f"state={i} leaves={n} gain={gain:.8g} exact={obj(x0)-obj(np.array(z,dtype=float)):.8g}",flush=True)
    rho=matrix_profile(rows,f)
    print(f"macro={depth} baseline={baseline:.13f} rho={rho:.13f} per digit={rho**(1/depth):.13f}",flush=True)
    if out: out.write_text(json.dumps(witness,separators=(",",":")),encoding="utf-8")


if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("source",type=Path);ap.add_argument("--depth",type=int,default=2)
    ap.add_argument("--output",type=Path);ap.add_argument("--f",type=float,default=.15492479)
    args=ap.parse_args()
    states=(load_data(args.source)["states"] if args.source.suffix==".tex" else json.loads(args.source.read_text(encoding="utf-8")))
    run(states,args.depth,args.f,args.output)
