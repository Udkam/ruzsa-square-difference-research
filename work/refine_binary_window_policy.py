"""Refine a binary policy by conditioning each child on its incoming branch."""
import argparse
from copy import deepcopy
from fractions import Fraction as F
from math import lcm
from pathlib import Path
import json
from search_binary_window_substitutions import load_data,windows,placed,check,improve,profile


def pair(x):
    return [x.numerator,x.denominator]


def window_data(w):
    ds=[x.denominator for v in w if v for x in v]
    den=lcm(*ds)
    return [a for v in w for a in (tuple(int(x*den) for x in v) if v else (-1,-1))]+[den]


def refine(original):
    old=deepcopy(original)
    states=deepcopy(original)
    for i,s in enumerate(original):
        J=placed(s,original)
        bounds=[]
        for k,j in enumerate(J):
            if j is None:
                bounds.append(None)
                continue
            lo,hi=windows(s)[k%2]
            prev=J[(k-1)%8]; nxt=J[(k+1)%8]
            if prev:
                lo=max(lo,(prev[1]+j[0])/2)
            if nxt:
                hi=min(hi,(j[1]+nxt[0])/2)
            bounds.append((lo,hi))
        for ix,b in enumerate(s["branches"]):
            r=b["r"]; j=b["child"]; sw=b["swap"]; rf=b["reflect"]
            u=F(*b["scale"]); theta=F(*b["shift"])
            W=[None,None]
            for pi,v in enumerate((bounds[r],bounds[r+4])):
                if v is not None:
                    lo,hi=((a-theta)/u for a in v)
                    W[pi^sw]=(1-hi,1-lo) if rf else (lo,hi)
            a=min(v[0] for v in W if v)
            w=max(v[1] for v in W if v)-a
            normalized=[tuple((x-a)/w for x in v) if v else None for v in W]
            new=dict(windows=window_data(normalized),branches=deepcopy(old[j]["branches"]))
            for child in new["branches"]:
                child["scale"]=pair(F(*child["scale"])/w)
                child["shift"]=pair((F(*child["shift"])-a)/w)
            parent=states[i]["branches"][ix]
            parent["scale"]=pair(u*w)
            parent["shift"]=pair(theta+u*(1-a-w if rf else a))
            parent["child"]=len(states)
            states.append(new)
    check(states)
    return states


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("source",type=Path)
    ap.add_argument("--rounds",type=int,default=4)
    ap.add_argument("--f",type=float,default=.15492479)
    ap.add_argument("--output",type=Path,required=True)
    args=ap.parse_args()
    initial=load_data(args.source)["states"]
    states=refine(initial)
    print(f"refined {len(initial)} states to {len(states)}", flush=True)
    improve(states,args.f,args.rounds)
    args.output.write_text(json.dumps(states,separators=(",",":")),encoding="utf-8")
