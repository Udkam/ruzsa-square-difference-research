"""Local search in high-defect SCC windows, preserving outside chain ranks."""
from math import log
from pathlib import Path
from random import Random
from time import monotonic
import argparse
import json
import search_joint_prime_states as joint
from search_paley_chain_intervals import kernels


def run(p,q,tp,tq,kp,kq,seconds,dest,seed):
    rng=Random(seed)
    P,rawp=kernels(p,tp);Q,rawq=kernels(q,tq)
    minp=max(map(lambda x:len(x[0]),rawp[kp]))-1
    minq=max(map(lambda x:len(x[0]),rawq[kq]))-1
    opts=[(a,b) for a in rawp[kp] if len(a[0])>=minp for b in rawq[kq] if len(b[0])>=minq]
    rng.shuffle(opts)
    end=monotonic()+seconds;record=0;rounds=0
    while monotonic()<end:
        ap,bq=rng.choice(opts)
        a=ap[0];b=bq[0]
        pts=[(x,y) for x in a for y in b]
        out=[sum(1<<j for j,(v,w) in enumerate(pts) if (x,y)!=(v,w) and
                 ((P[x]>>v&1) or x==v) and ((Q[y]>>w&1) or y==w)) for x,y in pts]
        joint.incoming=[sum(1<<v for v,s in enumerate(out) if s>>i&1) for i in range(len(out))]
        bestpool=[];best=0
        for iteration in range(500):
            if bestpool and rng.random()<.93:
                parent=rng.choice(bestpool)[2]
                k=max(1,int(len(parent)*rng.uniform(.015,.45)))
                cut=set(rng.sample(range(len(parent)),k))
                word=[x for i,x in enumerate(parent) if i not in cut]
            else:word=[rng.randrange(len(pts))]
            joint.extend(word,out,rng)
            rounds+=1;w=len(word)
            if w>record:
                record=w
                print("best local",record,"target",kp*kq+1,flush=True)
            if w>kp*kq:
                dat=dict(p=p,q=q,ppre=ap[1],ppost=ap[2],qpre=bq[1],qpost=bq[2],local=[pts[j] for j in word],kp=kp,kq=kq)
                dest.write_text(json.dumps(dat),encoding="utf-8");print(dat,flush=True);return
            if best>=w and rng.random()<.72:continue
            best=max(w,best);bestpool.append((w,rng.random(),word));bestpool.sort(reverse=True);del bestpool[14:]
            if monotonic()>=end:break
    print("final",p,q,kp,kq,"local best",record,"baseline",kp*kq,"runs",rounds,flush=True)


if __name__=="__main__":
    a=argparse.ArgumentParser()
    for arg in ("p","q","tp","tq","kp","kq"):a.add_argument(arg,type=int)
    a.add_argument("seconds",type=float);a.add_argument("dest",type=Path);a.add_argument("--seed",type=int,default=98548)
    t=a.parse_args();run(t.p,t.q,t.tp,t.tq,t.kp,t.kq,t.seconds,t.dest,t.seed)
