"""Verify a variable-length binary return dictionary and a tangent upper bound.

Uses Python's standard library and the project's outward rational power arithmetic.
"""
import argparse
from collections import Counter
from fractions import Fraction as F
import json
from math import ceil
from pathlib import Path
from search_binary_window_substitutions import load_data, windows
from interval_moment_dual import maximum_antichain, cover_edges
from verify_interval_repacking import SCALE, power_lower, power_upper


def original_words(states,depth):
    stops=[];remaining=[]
    def walk(j,k,u,v):
        present=[p for p,w in enumerate(windows(states[j])) if w is not None]
        if len(present)==1:
            assert {b["r"] for b in states[j]["branches"]}=={present[0],present[0]+2}
            assert all(b["child"]==1 for b in states[j]["branches"])
            stops.append((k,(u+v*present[0])%(2*4**k)))
        elif k==depth:
            remaining.append(j)
        else:
            for b in states[j]["branches"]:
                walk(b["child"],k+1,u+v*(b["r"]+4*b["swap"]),v*4*(1-2*int(b["reflect"])))
    walk(1,0,0,1)
    return set(stops),Counter(remaining)


def verify(source,certificate,depth,f,g1,g2):
    states=load_data(source)["states"]
    raw=json.loads(certificate.read_text(encoding="utf-8"))
    leaves=sorted((k,r,F(s,t),F(n,d)) for k,r,s,t,n,d in raw)
    actual={(k,r) for k,r,_,_ in leaves}
    known,remaining=original_words(states,depth)
    known1,remaining1=original_words(states,depth+1)
    assert len(actual)==len(leaves) and actual==known and remaining==remaining1
    tail_count=len(known1)-len(known)
    assert tail_count>0
    # An increasing right endpoint ordering is topological on the strict interval edges.
    leaves.sort(key=lambda h:h[2]+h[3])
    masks=[0]*len(leaves)
    for i,(k,r,t,w) in enumerate(leaves):
        assert 1<=k<=depth and 0<=r<2*4**k and 0<=t<t+w<=1
        for j,(l,s,u,v) in enumerate(leaves):
            if i==j:continue
            m=min(k,l);mod=2*4**m;delta=(s-r)%mod
            assert delta%(4**m)!=0
            valuation=(delta&-delta).bit_length()-1
            if valuation%2==0 and (delta>>valuation)%8==1:
                assert t+w<=u and i<j
                masks[j]|=1<<i
    base=F(power_lower(F(1,4),g1),SCALE)
    lower=sum(2*base**(k+1)*F(power_lower(w,f/32),SCALE)**32 for k,_,_,w in leaves)
    assert lower>1
    if g2 is None:
        print(f"leaves={len(leaves)}, lower margin > {int((lower-1)*10**18)}e-18")
        return
    upper_base=power_upper(F(1,4),g2);cap=10**13
    coeff=[ceil(2*cap*upper_base**(k+1)/F(power_lower(w,(1-f)/32),SCALE)**32)
           for k,_,_,w in leaves]
    covers,anc=cover_edges(masks)
    flow,chain=maximum_antichain(coeff,covers,anc)
    upper=((1-f)*sum(c*w for c,(_,_,_,w) in zip(coeff,leaves))+f*(sum(coeff)-flow))/cap
    tail=2*tail_count*upper_base**(depth+2)/(1-upper_base)
    assert upper+tail<1
    print(f"leaves={len(leaves)}, edges={sum(x.bit_count() for x in masks)}, "
          f"covers={len(covers)}, omitted frontier={dict(remaining)}, "
          f"new leaves per depth={tail_count}")
    print(f"f={f} lower exponent={g1} row margin > {int((lower-1)*10**18)}e-18")
    print(f"upper exponent={g2} tail < {ceil(tail*10**18)}e-18, "
          f"full deficit > {int((1-upper-tail)*10**18)}e-18")


if __name__=="__main__":
    ap=argparse.ArgumentParser(); ap.add_argument("source",type=Path);ap.add_argument("certificate",type=Path)
    ap.add_argument("--depth",type=int,default=23);ap.add_argument("--f",default=".15492478891693")
    ap.add_argument("--gamma",default=".758075833220");ap.add_argument("--upper",default=".758075833280")
    ap.add_argument("--lower-only",action="store_true");a=ap.parse_args()
    verify(a.source,a.certificate,a.depth,F(a.f),F(a.gamma),None if a.lower_only else F(a.upper))
