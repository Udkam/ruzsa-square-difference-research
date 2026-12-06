"""Insert a return interval while clipping conflicting predecessor and successor intervals."""
from fractions import Fraction as F
from pathlib import Path
import argparse,json
import numpy as np
from scipy.optimize import minimize
from scan_binary_return_insertions import square_test


def expand(source):
    rows=json.loads(source.read_text(encoding='utf-8'))
    if len(rows[0])==7:
        return [(k,r,F(s,t),F(w,z)) for _,k,r,s,t,w,z in rows]
    return [(k+1,b%(4**(k+1)),F(s,t),F(w,z))
            for k,r,s,t,w,z in rows for b in [r,r+2*4**k]]


def search(data,kmax,f,gamma):
    scale=np.array([4**(-gamma*k) for k,r,t,w in data])
    starts=np.array([float(t) for k,r,t,w in data]);w0=np.array([float(w) for k,r,t,w in data])
    ends=starts+w0;oldtotal=np.dot(scale,w0**f)
    # Candidate continuous cells come from timeline changes of the shallowest returns.
    anchors=sorted({F(0),F(1)}|{x for k,r,t,w in data if k<=6 for x in (t,t+w)})
    grid=np.array(sorted(set(map(float,anchors))|{float((x+y)/2) for x,y in zip(anchors,anchors[1:])}))
    W=np.maximum(0,grid[None,:]-grid[:,None])**f
    oldmass=scale*w0**f
    costleft=oldmass[None,:]-scale[None,:]*np.minimum(w0,np.maximum(0,grid[:,None]-starts))**f
    costright=oldmass[None,:]-scale[None,:]*np.minimum(w0,np.maximum(0,ends-grid[:,None]))**f
    best=None
    for k in range(1,kmax+1):
        high=-np.inf; hit=None; aweight=4**(-gamma*k)
        for a in range(4**k):
            pre=[];post=[];conflict=[]
            for idx,(l,r,t,w) in enumerate(data):
                e=min(k,l);delta=a-r
                if not delta%4**e:conflict.append(idx)
                elif square_test(delta,e):pre.append(idx)
                elif square_test(-delta,e):post.append(idx)
            fixed=sum(oldmass[conflict])
            vals=aweight*W-costleft[:,pre].sum(axis=1)[:,None]-costright[:,post].sum(axis=1)[None,:]-fixed
            vals[grid[:,None]>=grid[None,:]]=-np.inf
            ix=np.unravel_index(vals.argmax(),vals.shape);val=vals[ix]
            if val < max(-1e-5,high)-1e-8:continue
            x=[grid[ix[0]],grid[ix[1]]]
            ps,pw,pc=starts[pre],w0[pre],scale[pre]
            se,sw,sc=ends[post],w0[post],scale[post]
            before=sum(oldmass[pre])+sum(oldmass[post])+fixed
            def fun(u):
                s,t=u;e=t-s
                return before-aweight*max(e,0)**f-np.dot(pc,np.clip(s-ps,0,pw)**f)-np.dot(sc,np.clip(se-t,0,sw)**f)
            def jac(u):
                s,t=u;ok=(ps<s)&(s<ps+pw);ok2=(se-sw<t)&(t<se)
                d=aweight*f*max(t-s,1e-30)**(f-1)
                return [d-f*np.dot(pc[ok],(s-ps[ok])**(f-1)),-d+f*np.dot(sc[ok2],(se[ok2]-t)**(f-1))]
            opt=minimize(fun,x,jac=jac,method="SLSQP",constraints=[dict(type='ineq',fun=lambda x:x[1]-x[0],jac=lambda x:[-1.,1.])],bounds=[(0,1)]*2,options=dict(ftol=1e-14,maxiter=60))
            if -opt.fun>val: val=-opt.fun;x=opt.x.tolist()
            if val>high:high=val;hit=(k,a,x,pre,post,conflict)
        print(f"depth={k}, largest gain={high:.11g}, candidate={(hit[1],hit[2]) if hit else None}",flush=True)
        if hit and (best is None or high>best[0]):best=(high,hit)
    if not best or best[0]<1e-9:return None
    k,a,x,pre,post,cf=best[1];s,t=[F(round(v*10**13),10**13) for v in x]
    pre,post,cf=map(set,(pre,post,cf));update=[]
    for j,(oldk,r,lo,w) in enumerate(data):
        if j in cf:continue
        hi=lo+w
        if j in pre:hi=min(s,hi)
        if j in post:lo=max(t,lo)
        if hi>lo:update.append((oldk,r,lo,hi-lo))
    update.append((k,a,s,t-s))
    return update


if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("source",type=Path);ap.add_argument("--depth",type=int,default=5)
    ap.add_argument("--out",type=Path);ap.add_argument("--f",type=float,default=.15492478891693)
    ap.add_argument("--gamma",type=float,default=.758075833);a=ap.parse_args();data=expand(a.source)
    update=search(data,a.depth,a.f,a.gamma)
    if update and a.out:a.out.write_text(json.dumps([[1,k,r,*s.as_integer_ratio(),*w.as_integer_ratio()] for k,r,s,w in update],separators=(",",":")),encoding='utf-8')
