"""Find absent root-return residue classes that may extend an exact scalar policy."""
import argparse
from collections import deque
from fractions import Fraction as F
from pathlib import Path
import json


def square_test(d,k):
    m=d%(4**k)
    if m==0:return True
    e=(m&-m).bit_length()-1
    if e%2: return False
    bits=min(3,2*k-e)
    return (m>>e)%2**bits==1


def ordering(data):
    n=len(data);edges=[[] for _ in data];inc=[0]*n
    for i,(k,a,t,w) in enumerate(data):
        for j,(l,b,u,v) in enumerate(data):
            if i==j:continue
            assert (b-a)%4**min(k,l)
            if square_test(b-a,min(k,l)):
                assert t+w<=u
                edges[i].append(j);inc[j]+=1
    q=deque(i for i,v in enumerate(inc) if not v);top=[]
    while q:
        i=q.popleft();top.append(i)
        for j in edges[i]:
            inc[j]-=1
            if not inc[j]:q.append(j)
    assert len(top)==n
    reach=[1<<i for i in range(n)]
    for i in reversed(top):
        for j in edges[i]:reach[i]|=reach[j]
    return reach


def scan(data,depth):
    reach=ordering(data);best=[];summary=[]
    for k in range(1,depth+1):
        cnt=possible=free=touch=0
        for a in range(4**k):
            if any((r-a)%4**min(k,l)==0 for l,r,_,_ in data):continue
            cnt+=1
            p=0;s=0;lo=F(0);hi=F(1)
            for j,(l,r,t,w) in enumerate(data):
                if square_test(a-r,min(k,l)):
                    p|=1<<j;lo=max(lo,t+w)
                if square_test(r-a,min(k,l)):
                    s|=reach[j];hi=min(hi,t)
            if s&p:continue
            possible+=1;gap=hi-lo
            if gap>0:free+=1
            if not gap:touch+=1
            best.append((float(gap),k,a,lo,hi))
        summary.append((k,cnt,possible,free,touch))
    return sorted(best,reverse=True),summary


if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("source",type=Path);ap.add_argument("--depth",type=int,default=5)
    a=ap.parse_args();raw=json.loads(a.source.read_text(encoding="utf-8"));data=[]
    for k,r,s,t,w,z in raw:
        for b in [r,r+2*4**k]:data.append((k+1,b%(4**(k+1)),F(s,t),F(w,z)))
    best,summary=scan(data,a.depth)
    print(f"(depth, prefix free, acyclic, positive gap, zero gap): {summary}")
    for gap,k,r,lo,hi in best[:10]:print(k,r,gap,float(lo),float(hi))
