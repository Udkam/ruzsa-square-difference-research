"""Certify a longer composite digit schedule for square-difference-free sets.

The input is the self-contained TeX attachment for Naslund's 0.7580758318 bound.
It is read as data. Only the JSON in the pinned embedded archive is used.
"""
import argparse
import base64
import hashlib
import io
import math
import re
import zipfile
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path

from verify_interval_repacking import (
    ALPHA, ARCHIVE_HASH, POWERS, SCALE, binary_parameter, earliest, find_json,
    incoming, log_bounds, power_lower, power_upper, repack,
)


def pinned_archive(source):
    raw = source.read_text(encoding="utf-8")
    blob = re.search(r'PAYLOAD\s*=\s*"""(.*?)"""', raw, re.DOTALL)
    assert blob
    payload = base64.b64decode("".join(blob[1].split()), validate=True)
    assert hashlib.sha256(payload).hexdigest() == ARCHIVE_HASH
    return zipfile.ZipFile(io.BytesIO(payload))


class Schedule:
    def __init__(self, data, reverse=False):
        self.ps = data["primes"]
        self.points = [tuple(map(tuple, v)) for v in data["points"]]
        self.widths = data["width_numerators"]
        self.incoming = incoming(self.points, self.ps, 1)
        assert all(w > 0 for w in self.widths)
        self.starts = earliest(self.incoming, self.widths)
        self.L = max(a+w for a,w in zip(self.starts,self.widths))
        if reverse:
            self.points = [tuple(tuple((-v) % p for v in w) for w,p in zip(x,self.ps))
                           for x in reversed(self.points)]
            self.starts = list(reversed([self.L-l-w for l,w in zip(self.starts,self.widths)]))
            self.widths = self.widths[::-1]
            self.incoming = incoming(self.points,self.ps,1)
        self.ends = [a+w for a,w in zip(self.starts,self.widths)]
        assert min(self.starts) >= 0 and max(self.ends) <= self.L
        # Verify separation for every directed edge independently of the longest-path routine.
        pending = (1 << len(self.points))-1
        order = sorted(range(len(self.points)),key=self.ends.__getitem__)
        k = 0
        for b in sorted(range(len(self.points)),key=self.starts.__getitem__):
            while k<len(order) and self.ends[order[k]]<=self.starts[b]:
                pending ^= 1 << order[k]
                k += 1
            assert not (self.incoming[b] & pending)


def first_for_predecessors(masks, times, default):
    first = [default]*len(masks)
    unseen = (1 << len(masks))-1
    for b in sorted(range(len(masks)),key=times.__getitem__):
        hits = masks[b] & unseen
        unseen ^= hits
        while hits:
            bit = hits & -hits
            hits ^= bit
            first[bit.bit_length()-1] = times[b]
    return first


def late_extensions(outer, inner):
    """Widths and relative corrections, stored as integer numerators."""
    n=len(outer.points)
    group_masks = [defaultdict(int),defaultdict(int)]
    for i,pair in enumerate(outer.points):
        for k,word in enumerate(pair):
            group_masks[k][word] |= 1 << i
    none, first, second = [],[],[]
    for (x,y),mask in zip(outer.points,outer.incoming):
        same_x = mask & group_masks[0][x]
        same_y = mask & group_masks[1][y]
        assert not (same_x & same_y)
        none.append(mask ^ same_x ^ same_y)
        first.append(same_x)
        second.append(same_y)
    scale=outer.L*inner.L
    universal=first_for_predecessors(none,[l*inner.L for l in outer.starts],scale)
    terminals=(1 << len(inner.points))-1
    for mask in inner.incoming:
        terminals &= ~mask
    squares=[{i*i%p for i in range(1,p)} for p in outer.ps]
    def accepts(x,y,k):
        return next(((b-a)%outer.ps[k] in squares[k] for a,b in zip(x,y) if a!=b),True)
    corrections=Counter()
    while terminals:
        bit=terminals & -terminals
        terminals ^= bit
        t=bit.bit_length()-1
        cap=list(universal)
        for k,masks in enumerate((first,second)):
            minimum=min(st for pair,st in zip(inner.points,inner.starts)
                        if accepts(inner.points[t][k],pair[k],k))
            times=[l*inner.L+w*minimum for l,w in zip(outer.starts,outer.widths)]
            limits=first_for_predecessors(masks,times,scale)
            cap=[min(a,b) for a,b in zip(cap,limits)]
        for i in range(n):
            start=outer.starts[i]*inner.L+outer.widths[i]*inner.starts[t]
            old=outer.widths[i]*inner.widths[t]
            new=cap[i]-start
            assert old<=new<=scale
            if new>old:corrections[old,new]+=1
    return scale,corrections


def corrected_power(outer,inner,corrections,f):
    scale=outer.L*inner.L
    base=Fraction(sum(power_lower(Fraction(w,outer.L),f) for w in outer.widths),SCALE)
    inner_base=Fraction(sum(power_lower(Fraction(w,inner.L),f) for w in inner.widths),SCALE)
    extra=0
    for (old,new),mult in corrections.items():
        # f/2 ensures the Taylor lower proof remains in its stated range.
        a=Fraction(power_lower(Fraction(new,scale),f/2),SCALE)**2
        b=power_upper(Fraction(old,scale),f)
        if a>b:
            diff=a-b
            extra+=mult*(diff.numerator*SCALE//diff.denominator)
    q=base*inner_base+Fraction(extra,SCALE)
    return Fraction(q.numerator*SCALE//q.denominator,SCALE)


def solve(source,alpha,span_after_exchange=False,chord_path=None):
    grid=10**13
    c=2*alpha-1
    powers=[]
    def save(name,f,margin):
        assert margin>0 and f>0,(name,f,margin)
        powers.append(f)
        print(name,"f",f,"log margin",float(margin/SCALE),flush=True)
    with pinned_archive(source) as z:
        for p,chain in find_json(z,"capacity-bound/bound")["prime_chains"]:
            residues={i*i%p for i in range(1,p)}
            assert all((b-a)%p in residues for i,a in enumerate(chain) for b in chain[i+1:])
            ls=log_bounds(Fraction(len(chain)))[0]
            target=c*log_bounds(Fraction(p))[1]
            f=Fraction(math.floor((1-target/ls)*grid)-1,grid)
            save(str(p),f,(1-f)*ls-target)
        w215=repack(find_json(z,"/q215-"))
        ls215=[math.log(float(w)) for w in w215]
        joint=find_json(z,"/q437-")
        if span_after_exchange:
            from exchanged_interval_bound import changed_data
            from nested_path_span import exact_span
            joint=changed_data(joint)
        outer=Schedule(joint)
        inner=outer
        scale=outer.L*inner.L
        ls=[math.log(w/outer.L) for w in outer.widths]
        if span_after_exchange:
            span=exact_span(outer,inner)
            assert 0<span<scale
            print("nested span",span,"lexicographic span",scale,flush=True)
            if chord_path is None:
                def approx(f):
                    return math.fsum(math.exp(f*s) for s in ls)**2*(scale/span)**f
                def exact_nested(f):
                    single=Fraction(sum(power_lower(Fraction(w,outer.L),f) for w in outer.widths),SCALE)
                    return single**2/power_upper(Fraction(span,scale),f)
            else:
                from nested_chord_moment import ChordMoment
                chords=ChordMoment(chord_path,span,len(outer.points)*len(inner.points))
                print("chord nodes",len(chords.weights),flush=True)
                approx=chords.estimate
                exact_nested=chords.lower
        else:
            scale,corr=late_extensions(outer,inner)
            print("terminal corrections",sum(corr.values()),"distinct",len(corr),flush=True)
            delta=[(math.log(a/scale),math.log(b/scale),m) for (a,b),m in corr.items()]
            def approx(f):
                full=math.fsum(math.exp(f*s) for s in ls)**2
                return full+math.fsum(m*(math.exp(f*b)-math.exp(f*a)) for a,b,m in delta)
            def exact_nested(f):
                return corrected_power(outer,inner,corr,f)
        for name,base,estimate,exact in [
            ("215",215**3,lambda f:math.fsum(math.exp(f*s) for s in ls215),
             lambda f: Fraction(sum(power_lower(w,f) for w in w215),SCALE)),
            ("437 nested",(19**3*23**2)**2,approx,exact_nested),
        ]:
            target=c*log_bounds(Fraction(base))[1]
            lo,hi=0.,0.3
            for _ in range(48):
                mid=(lo+hi)/2
                if math.log(estimate(mid))>float(target/SCALE):
                    lo=mid
                else:hi=mid
            f=Fraction(math.floor(lo*grid)-5,grid)
            save(name,f,log_bounds(exact(f))[0]-target)
        binary=find_json(z,"/binary-cert-")
        change=(alpha-ALPHA)*log_bounds(Fraction(4))[1]
        lo,hi=0,int(POWERS[2]*grid)
        while lo<hi:
            mid=(lo+hi+1)//2
            _,margin=binary_parameter(binary,Fraction(mid,grid))
            if margin>change:lo=mid
            else:hi=mid-1
        f=Fraction(lo,grid)
        _,margin=binary_parameter(binary,f)
        save("binary",f,margin-change)
    slack=sum(powers)-alpha
    print("alpha",alpha,"budget slack",slack,"=",float(slack),flush=True)
    assert slack>0


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to enable certificate checks.")
    ap=argparse.ArgumentParser()
    ap.add_argument("source",type=Path)
    ap.add_argument("--alpha",type=Fraction)
    ap.add_argument("--chord-bins",type=Path,
                    help="Use the integer chord histogram from the repacking verifier.")
    method=ap.add_mutually_exclusive_group()
    method.add_argument("--terminal-only",dest="span_after_exchange",action="store_false",
                        help="Use the original low words and extend terminal intervals.")
    method.add_argument("--span-after-exchange",dest="span_after_exchange",action="store_true",
                        help="Use the exchanged low words and the exact nested path span (default).")
    ap.set_defaults(span_after_exchange=True)
    args=ap.parse_args()
    if args.chord_bins is not None and not args.span_after_exchange:
        ap.error("The chord histogram is for the exchanged low words.")
    if args.alpha is None:
        args.alpha=Fraction("0.75807627" if args.span_after_exchange else "0.7580758618")
    solve(args.source,args.alpha,args.span_after_exchange,args.chord_bins)
