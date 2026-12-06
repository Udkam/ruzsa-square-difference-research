"""Price each return word against the exact currently occupied time intervals."""
from collections import defaultdict
from fractions import Fraction as F
import argparse,json
from pathlib import Path
import numpy as np
from scan_binary_return_insertions import square_test


def priced_insertions(data,maxdepth,f,gamma):
    om=[4**(-gamma*k)*float(w)**f for k,_,_,w in data]
    retain=[]
    for k in range(1,maxdepth+1):
        bestk=[]
        for a in range(4**k):
            mandatory=[];pre=defaultdict(float);post=defaultdict(float)
            for j,(l,r,t,w) in enumerate(data):
                e=min(k,l);delta=a-r
                if delta%(4**e)==0:
                    mandatory.append(j)
                elif square_test(delta,e):pre[t+w]+=om[j]
                elif square_test(-delta,e):post[t]+=om[j]
            P=sorted(set(pre)|{F(0)});S=sorted(set(post)|{F(1)})
            xp=np.array([float(p) for p in P]);xs=np.array([float(s) for s in S])
            pre_cost=np.cumsum([pre[p] for p in P][::-1])[::-1]-np.array([pre[p] for p in P])
            post_cost=np.cumsum([post[s] for s in S])-np.array([post[s] for s in S])
            width=xs[None,:]-xp[:,None]
            vals=4**(-k*gamma)*np.maximum(width,0)**f-pre_cost[:,None]-post_cost[None,:]-sum(om[j] for j in mandatory)
            vals[width<1e-15]=-np.inf
            ix=np.unravel_index(np.argmax(vals),vals.shape)
            val=float(vals[ix]);bestk.append((val,k,a,P[ix[0]],S[ix[1]]))
        bestk.sort(reverse=True)
        print('depth',k,'best',[(r,round(v,10),round(float(lo),5),round(float(hi),5)) for v,_,r,lo,hi in bestk[:4]],flush=True)
        retain+=bestk[:32]
    return sorted(retain,reverse=True)


if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("source",type=Path);ap.add_argument("--depth",type=int,default=5)
    ap.add_argument("--f",type=float,default=.15492478891693);ap.add_argument("--gamma",type=float,default=.758075833)
    a=ap.parse_args();data=[]
    for k,r,s,t,w,z in json.loads(a.source.read_text(encoding='utf-8')):
        for b in [r,r+2*4**k]:data.append((k+1,b%(4**(k+1)),F(s,t),F(w,z)))
    priced_insertions(data,a.depth,a.f,a.gamma)
