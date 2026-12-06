"""Try simultaneous changes of two child templates, optimizing all branch times continuously."""
from itertools import combinations, product
from pathlib import Path
from fractions import Fraction as F
import argparse, json
from optimize_binary_joint_placements import optimize, exact_placement, windows, image, profile, check


def run(states, f, indices, pool, out):
    shapes=[windows(s) for s in states]
    _,v=profile(states,f)
    templates={}
    for j,sw,rf in product(pool,(0,1),(0,1)):
        w=image(shapes[j],sw,rf)
        # Rank scaled templates by interval widths after global normalization.
        lo=min(z[0] for z in w if z);hi=max(z[1] for z in w if z)
        norm=tuple(tuple(round(float((a-lo)/(hi-lo)),4) for a in z) if z else None for z in w)
        weight=v[j]/float(hi-lo)**f
        if norm not in templates or templates[norm][0]<weight:
            templates[norm]=weight,(j,sw,rf)
    actions=[a for _,a in templates.values()]
    print("templates",len(actions),flush=True)
    for i in indices:
        s=states[i]
        original=[(b["r"],b["child"],b["swap"],b["reflect"]) for b in s["branches"]]
        before=sum(v[b["child"]]*float(F(*b["scale"]))**f for b in s["branches"])
        best=before; best_b=None; scans=0; fits=0
        for k,l in combinations(range(len(original)),2):
            for ak,al in product(actions,repeat=2):
                if ak==original[k][1:] or al==original[l][1:]: continue
                ch=original.copy();ch[k]=(original[k][0],*ak);ch[l]=(original[l][0],*al)
                res=optimize(shapes[i],ch,shapes,f,v);scans+=1
                if res is None: continue
                fits+=1
                if res[0] < best+2e-9: continue
                q=exact_placement(res,ch)
                if not q: continue
                val=sum(v[b["child"]]*float(F(*b["scale"]))**f for b in q)
                if val>best+2e-9:
                    best=val;best_b=q
        if best_b: s["branches"]=best_b
        check(states)
        print(f"state={i} checked={scans} feasible={fits} exact gain={best-before:.9g} rho={profile(states,f)[0]:.14f}",flush=True)
        if out: out.write_text(json.dumps(states,separators=(",",":")),encoding="utf-8")


if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("source",type=Path);ap.add_argument("--output",type=Path)
    ap.add_argument("--states",default="1,19,23");ap.add_argument("--pool",default="0,1,2,3,5,6,7,11,19,23")
    ap.add_argument("--f",type=float,default=.15492479);args=ap.parse_args()
    run(json.loads(args.source.read_text(encoding="utf-8")),args.f,list(map(int,args.states.split(","))),list(map(int,args.pool.split(","))),args.output)
