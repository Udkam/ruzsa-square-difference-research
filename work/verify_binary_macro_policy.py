"""Verify a rational 4^k binary macro-policy using outward rational powers."""
import argparse
from fractions import Fraction as F
from pathlib import Path
import json
from search_binary_window_substitutions import load_data, windows
from verify_interval_repacking import SCALE, power_lower, log_bounds


def verify(source, witness, depth, f, gamma):
    states=load_data(source)['states']
    shapes=list(map(windows,states)); rows=[]
    base=4**depth; modulus=2*base
    squares={r*r%modulus for r in range(modulus)}
    data=json.loads(witness.read_text(encoding="utf-8"))
    assert len(data)==len(states) and shapes[1]==[(F(0),F(1)),(F(0),F(1))]
    actual_edges=containments=0
    for i,row in enumerate(data):
        assert len({o%base for _,o,_,_,_,_,_ in row})==len(row)
        J=[]
        for leaf,(j,offset,slope,a,b,t,e) in enumerate(row):
            assert slope in (-base,base) and 0<=j<len(states)
            scale=F(a,b); shift=F(t,e); assert scale>0
            for parity,w in enumerate(shapes[j]):
                if w is None: continue
                tag=(offset+slope*parity)%modulus
                lower,upper=(1-w[1],1-w[0]) if slope<0 else w
                lower=shift+scale*lower;upper=shift+scale*upper
                parent=shapes[i][tag%2]
                assert parent is not None and parent[0]<=lower<upper<=parent[1]
                J.append((leaf,tag,lower,upper));containments+=1
        for li,ki,lo,hi in J:
            for lj,kj,ljlow,hj in J:
                if li!=lj and (kj-ki)%modulus in squares:
                    assert hi<=ljlow
                    actual_edges+=1
        rows.append([(j,power_lower(F(a,b),f)) for j,_,_,a,b,_,_ in row])
    vals=[10**32]*len(data)
    root=1
    for _ in range(180):
        z=[sum(w*vals[j] for j,w in row) for row in rows]
        vals=[w*10**32//z[root] for w in z]
    assert min(vals)>0
    perron=min(F(sum(w*vals[j] for j,w in row),SCALE*vals[i]) for i,row in enumerate(rows))
    margin=log_bounds(perron)[0]-gamma*depth*log_bounds(F(4))[1]
    assert margin>0
    print(f"depth={depth}, exponent={gamma}, f={f}, entries={sum(map(len,rows))}, "
          f"window containments={containments}, oriented inequalities={actual_edges}, "
          f"logarithmic row margin>{int(margin*10**16/SCALE)}e-16")


if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("source",type=Path);ap.add_argument("policy",type=Path)
    ap.add_argument("--depth",type=int,required=True);ap.add_argument("--f",default="0.15492478891693")
    ap.add_argument("--gamma",default="0.758075832240")
    args=ap.parse_args()
    verify(args.source,args.policy,args.depth,F(args.f),F(args.gamma))
