"""Retime Naslund's 5,43 schedule on its common ordered endpoint grid."""

import argparse
import hashlib
import math
import sys
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHORD_HASH = "05cd4fd7bfc29756c40f42005a2d3d9defe000b54c163d85a1b18a0fe4497b2c"
sys.path.insert(0, str(ROOT / "research"))
from nested_interval_bound import pinned_archive
from verify_interval_repacking import earliest, find_json, incoming, repack


def original(source):
    with pinned_archive(source) as archive:
        data = find_json(archive, "/q215-")
    base = repack(data)
    points = data["points"]
    inc = incoming(points, data["primes"], 1)
    span = math.lcm(*(w.denominator for w in base))
    widths = [int(w * span) for w in base]
    starts = earliest(inc, widths)
    ends = [s + w for s, w in zip(starts, widths)]
    actual_span = max(ends)
    assert actual_span <= span
    edges = sorted(set([0, *starts, *ends]))
    index = {e: i for i, e in enumerate(edges)}
    print("rows",len(points),"cells",len(edges)-1,"actual span/input",actual_span,span,flush=True)
    return inc, edges, [index[x] for x in starts], [index[x] for x in ends]


def retime(edges, left, right, steps=100000, power=0.0265, precision=10**16):
    import numpy as np
    actual_span=edges[-1]
    left,right=np.array(left),np.array(right)
    lengths = np.array([b-a for a,b in zip(edges,edges[1:])], dtype=float) / actual_span
    prefix = np.r_[0., np.cumsum(lengths)]
    before = np.sum((prefix[right]-prefix[left])**power)
    for t in range(steps):
        marginal = (prefix[right]-prefix[left])**(power-1)
        jump = np.bincount(left,weights=marginal,minlength=len(edges))
        jump -= np.bincount(right,weights=marginal,minlength=len(edges))
        gradient = np.maximum(0.,np.cumsum(jump)[:-1])
        lengths *= gradient
        lengths /= np.sum(lengths)
        prefix = np.r_[0.,np.cumsum(lengths)]
        if (t+1) in (1,5,20,100,steps):
            print(t+1, np.sum((prefix[right]-prefix[left])**power)/before-1,flush=True)
    integer_grid = [min(precision,math.floor(float(p/prefix[-1])*precision)) for p in prefix]
    integer_grid[0],integer_grid[-1]=0,precision
    return integer_grid


def checked_widths(inc, left, right, integer_grid):
    precision=integer_grid[-1]
    assert len(integer_grid)==4858 and integer_grid[0]==0 and precision==10**16
    assert all(v<=w for v,w in zip(integer_grid,integer_grid[1:]))
    new_starts = [integer_grid[i] for i in left]
    new_ends = [integer_grid[i] for i in right]
    result = [y-x for x,y in zip(new_starts,new_ends)]
    assert min(result)>0
    # Independent verification of every actual directed precedence edge.
    unfinished=(1<<len(inc))-1
    order=sorted(range(len(inc)),key=new_ends.__getitem__)
    cursor=0
    for j in sorted(range(len(inc)),key=new_starts.__getitem__):
        while cursor<len(order) and new_ends[order[cursor]]<=new_starts[j]:
            unfinished ^= 1<<order[cursor]
            cursor+=1
        assert not inc[j]&unfinished
    digest=hashlib.sha256("\n".join(map(str,result)).encode("ascii")).hexdigest()
    print("positive min",min(result),"span",precision,"width SHA256",digest,flush=True)
    return [Fraction(w,precision) for w in result]


def check_bound(source, widths, alpha, chord_file=None):
    from verify_interval_repacking import (
        ALPHA, POWERS, SCALE, binary_parameter, log_bounds, power_lower,
    )
    from nested_chord_moment import ChordMoment
    grid=10**13
    budgets=[]
    def save(label, f, margin):
        assert margin>0 and f>0, (label,f,margin)
        budgets.append(f)
        print(label, int(f*grid), "lower log margin",float(margin/SCALE),flush=True)
    c=2*alpha-1
    with pinned_archive(source) as archive:
        for p, chain in find_json(archive,"capacity-bound/bound")["prime_chains"]:
            residues={x*x%p for x in range(1,p)}
            assert all((y-x)%p in residues for j,x in enumerate(chain) for y in chain[j+1:])
            lhs=log_bounds(Fraction(len(chain)))[0]
            target=c*log_bounds(Fraction(p))[1]
            f=Fraction(math.floor((1-target/lhs)*grid)-1,grid)
            save(p,f,(1-f)*lhs-target)
        if chord_file is None:
            chord_file=ROOT/"work"/"nested_goal_chords.txt"
            assert hashlib.sha256(chord_file.read_bytes()).hexdigest()==CHORD_HASH
            chord_span=99880987412437656345311188213180
        else:
            with chord_file.open(encoding="ascii") as stream:
                chord_span=int(next(stream))
        chord=ChordMoment(chord_file,chord_span,3645**2)
        logs=[math.log(float(w)) for w in widths]
        for label,base,estimate,exact in (
            ("5,43",215**3,lambda f:math.fsum(math.exp(f*w) for w in logs),
             lambda f:Fraction(sum(power_lower(w,f) for w in widths),SCALE)),
            ("19,23",(19**3*23**2)**2,chord.estimate,chord.lower),
        ):
            target=c*log_bounds(Fraction(base))[1]
            low,high=0.,0.3
            for _ in range(50):
                mid=(low+high)/2
                if math.log(estimate(mid))>float(target/SCALE):
                    low=mid
                else:
                    high=mid
            f=Fraction(math.floor(low*grid)-5,grid)
            save(label,f,log_bounds(exact(f))[0]-target)
        binary=find_json(archive,"/binary-cert-")
        change=(alpha-ALPHA)*log_bounds(Fraction(4))[1]
        lo,hi=0,int(POWERS[2]*grid)
        while lo<hi:
            mid=(lo+hi+1)//2
            _,margin=binary_parameter(binary,Fraction(mid,grid))
            if margin>change:
                lo=mid
            else:
                hi=mid-1
        f=Fraction(lo,grid)
        _,margin=binary_parameter(binary,f)
        save("binary",f,margin-change)
    slack=sum(budgets)-alpha
    print("alpha",alpha,"exact budget surplus",slack,flush=True)
    assert slack>0


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Certificate checks require assertions.")
    parser=argparse.ArgumentParser()
    parser.add_argument("--steps",type=int,default=100000)
    parser.add_argument("--source",type=Path,default=ROOT/"work"/"naslund-5a83f417.tex")
    parser.add_argument("--map",type=Path,default=ROOT/"work"/"retimed_joint_prime_grid.txt")
    parser.add_argument("--generate",action="store_true")
    parser.add_argument("--alternate-chords",type=Path,
                        help="Recompute the rational moment for a separately checked geometry.")
    parser.add_argument("--alpha",type=Fraction,default=Fraction("0.7580764250805"))
    args=parser.parse_args()
    inc,edges,left,right=original(args.source)
    if args.generate:
        integer_grid=retime(edges,left,right,args.steps)
        with args.map.open("w",encoding="ascii",newline="\n") as stream:
            stream.write("\n".join(map(str,integer_grid))+"\n")
    else:
        integer_grid=list(map(int,args.map.read_text(encoding="ascii").split()))
    check_bound(args.source,checked_widths(inc,left,right,integer_grid),args.alpha,args.alternate_chords)
