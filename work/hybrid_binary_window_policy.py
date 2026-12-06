"""Combine discrete binary policies with affine reuse of Naslund's parity windows."""
import argparse
from pathlib import Path
import numpy as np
from grid_binary_window_policy import build
from search_binary_window_substitutions import load_data, windows, image


def as_float(w):
    return [tuple(float(z) for z in a) if a else None for a in w]


def best_fit(p, bounds):
    active=[(v,g) for v,g in zip(p,bounds) if v is not None]
    if any(g is None for v,g in active):
        return 0
    lower=0;upper=float("inf")
    for v,g in active:
        for w,h in active:
            c=w[1]-v[0]; d=h[1]-g[0]
            if c>1e-14: upper=min(upper,d/c)
            elif c< -1e-14: lower=max(lower,d/c)
            elif d < -1e-14: return 0
    return upper if upper>0 and lower<=upper+1e-14 else 0


def hybrid(orig, g, f, steps=200):
    keys,choices=build(g)
    count=len(orig)
    sw=[as_float(windows(s)) for s in orig]
    for k in keys:
        n=max(r for l,r in k)
        sw.append([(l/n,r/n) if l>=0 else None for l,r in k])
    rows=[[[ (b['child'],(b['scale'][0]/b['scale'][1])**f)
              for b in st['branches'] ]] for st in orig]
    rows.extend([[( [(count+i,(s/den)**f) for i,s in action]) for action in aa] for den,aa in choices])
    offsets=np.cumsum([0]+[len(r) for r in rows])
    ix=np.zeros((offsets[-1],4),dtype=np.int32)
    coef=np.zeros_like(ix,dtype=float)
    for s,row in enumerate(rows):
        for j,a in enumerate(row,offsets[s]):
            for e,(i,u) in enumerate(a):
                ix[j,e]=i;coef[j,e]=u
    fits=np.zeros((len(sw),len(sw)))
    for j,w in enumerate(sw):
        variants=[image(w,swap,refl) for swap in [0,1] for refl in [0,1]]
        for i,bounds in enumerate(sw):
            fits[i,j]=max(best_fit(v,bounds) for v in variants)**f
    v=np.ones(len(sw))
    for _ in range(steps):
        vals=np.sum(coef*v[ix],axis=1)
        out=np.maximum.reduceat(vals,offsets[:-1])
        out=np.max(fits*out,axis=1)
        delta=(out/v)
        if np.max(delta)-np.min(delta)<1e-12: break
        v=(v+out)/(v[1]+out[1])
    print(f"grid={g}, H*A min={delta.min():.13f}, max={delta.max():.13f}, "
          f"at root {delta[1]:.13f}, rows={len(rows)}, placements={offsets[-1]}",flush=True)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('source',type=Path)
    ap.add_argument('grid',type=int,nargs='+')
    ap.add_argument('--f',type=float,default=.15492479)
    args=ap.parse_args()
    states=load_data(args.source)['states']
    for g in args.grid:
        hybrid(states,g,args.f)
