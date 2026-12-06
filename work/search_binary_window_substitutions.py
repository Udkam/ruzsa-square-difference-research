"""Search affine substitutions inside Naslund's fixed binary parity windows."""
import argparse
import base64
import hashlib
import io
import json
import math
import re
import sys
import zipfile
from fractions import Fraction as Rat
from pathlib import Path

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"research"))
from verify_interval_repacking import ARCHIVE_HASH, find_json

def load_data(source):
    text=source.read_text(encoding="utf-8")
    payload=base64.b64decode("".join(re.search(r'PAYLOAD\s*=\s*"""(.*?)"""',text,re.S)[1].split()),validate=True)
    assert hashlib.sha256(payload).hexdigest()==ARCHIVE_HASH
    with zipfile.ZipFile(io.BytesIO(payload)) as archive:
        return find_json(archive,"/binary-cert-")

def windows(s):
    a,b,c,d,q=s["windows"]
    return [None if l<0 else (Rat(l,q),Rat(r,q)) for l,r in ((a,b),(c,d))]

def image(w, swap, reflect):
    ans = w[::-1] if swap else w[:]
    if reflect:
        ans=[(1-u,1-l) if v is not None else None for v in ans for l,u in [v or (0,0)]]
    return ans

def placed(s,states):
    J=[None]*8
    for b in s["branches"]:
        u=Rat(*b["scale"]); t=Rat(*b["shift"])
        for pi,v in enumerate(image(windows(states[b["child"]]),b["swap"],b["reflect"])):
            if v is not None:
                J[b["r"]+4*pi]=tuple(t+u*z for z in v)
    return J

def check(states):
    for s in states:
        w=windows(s); h=placed(s,states)
        for k,j in enumerate(h):
            if j is None:
                continue
            lo,hi=w[k%2]
            assert lo<=j[0]<j[1]<=hi
            if h[(k+1)%8] is not None:
                assert j[1]<=h[(k+1)%8][0]
        assert len({b['r'] for b in s['branches']})==len(s['branches'])

def fit(pattern, bounds):
    active=[(v,g) for v,g in zip(pattern,bounds) if v is not None]
    if not active or any(g is None for _,g in active):
        return None
    upper=None; lower=0
    for (v,g) in active:
        for (w,h) in active:
            # g[0]-u*v[0] <= h[1]-u*w[1]
            c=w[1]-v[0]; d=h[1]-g[0]
            if c>0:
                upper=d/c if upper is None else min(upper,d/c)
            elif c<0:
                lower=max(lower,d/c)
            elif d<0:
                return None
    if upper is None or upper<=0 or upper<lower:
        return None
    return upper,max(g[0]-upper*v[0] for v,g in active)

def profile(states, f):
    v=[1.0]*len(states)
    for _ in range(240):
        out=[sum(float(Rat(*b["scale"]))**f*v[b["child"]] for b in s["branches"]) for s in states]
        shifted=[x+y for x,y in zip(out,v)]
        v=[x/shifted[1] for x in shifted]
    return out[1],v

def improve(states, f, rounds):
    patterns=[(i,sw,rf,image(windows(s),sw,rf)) for i,s in enumerate(states) for sw in (0,1) for rf in (0,1)]
    check(states)
    for n in range(rounds):
        rho,v=profile(states,f)
        changed=0
        for s in states:
            for r in range(4):
                w=windows(s)[r%2]
                if w is None:
                    continue
                h=placed(s,states)
                bounds=[]
                for k in (r,r+4):
                    lo=max(w[0], h[(k-1)%8][1]) if h[(k-1)%8] else w[0]
                    hi=min(w[1], h[(k+1)%8][0]) if h[(k+1)%8] else w[1]
                    bounds.append((lo,hi) if hi>lo else None)
                old=next((b for b in s["branches"] if b["r"]==r),None)
                best=float(Rat(*old["scale"]))**f*v[old["child"]] if old else 0
                candidate=None
                for i,sw,rf,p in patterns:
                    ans=fit(p,bounds)
                    if ans is None:
                        continue
                    u,t=ans
                    sc=float(u)**f*v[i]
                    if sc>best+5e-13:
                        best=sc
                        candidate=dict(r=r,child=i,swap=sw,reflect=rf,
                                       scale=[u.numerator,u.denominator],shift=[t.numerator,t.denominator])
                if candidate:
                    if old:
                        s["branches"].remove(old)
                    s["branches"].append(candidate)
                    changed+=1
        check(states)
        after=profile(states,f)[0]
        print(f"pass={n} changes={changed} rho={rho:.13f} -> {after:.13f}",flush=True)
        if not changed:
            break

if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("source",type=Path)
    ap.add_argument("--rounds",type=int,default=5)
    ap.add_argument("--f",type=float,default=.15492479)
    ap.add_argument("--output",type=Path)
    args=ap.parse_args()
    states=load_data(args.source)["states"]
    improve(states,args.f,args.rounds)
    if args.output:
        args.output.write_text(json.dumps(states,separators=(",",":")),encoding="utf-8")
