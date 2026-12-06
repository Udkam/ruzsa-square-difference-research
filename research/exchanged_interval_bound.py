"""Check three changes of CRT low words and certify all nine components.

The word order, interval placement, all directed square conditions, and
moment inequalities are reconstructed from the pinned public attachment.
"""
import argparse
from fractions import Fraction
from pathlib import Path

from nested_interval_bound import Schedule, pinned_archive
from optimize_interval_moment import verify_exponent
from verify_interval_repacking import find_json, repack


# Coordinates are the three compressed base-19 digits and the two base-23
# digits, both in least-significant-digit-first order. Indices are zero based.
REPLACEMENTS = {430: (201, 522), 1708: (2733, 275), 3526: (201, 511)}


def digits(x, p, depth):
    word = []
    for _ in range(depth):
        x, digit = divmod(x,p)
        word.append(digit)
    assert x == 0
    return tuple(word)


def possible(source, target, primes):
    for a,b,p in zip(source,target,primes):
        first = next(((y-x) % p for x,y in zip(a,b) if x != y),0)
        if first and pow(first,(p-1)//2,p) != 1:
            return False
    return True


def changed_data(data):
    original = Schedule(data)
    points = list(original.points)
    left = list(original.starts)
    right = list(original.ends)
    for i,(x,y) in REPLACEMENTS.items():
        points[i] = (digits(x,19,3),digits(y,23,2))
    assert len(points) == len(set(points))
    fixed = [i for i in range(len(points)) if i not in REPLACEMENTS]
    for i in REPLACEMENTS:
        left[i] = max((right[j] for j in fixed if possible(points[j],points[i],(19,23))),default=0)
        right[i] = min((left[j] for j in fixed if possible(points[i],points[j],(19,23))),default=original.L)
        assert right[i]-left[i] > original.widths[i]
    for i in REPLACEMENTS:
        for j in REPLACEMENTS:
            if i!=j and possible(points[i],points[j],(19,23)):
                assert right[i]<=left[j]
    order=sorted(range(len(points)),key=left.__getitem__)
    return {"primes":[19,23],"points":[points[j] for j in order],
            "width_numerators":[right[j]-left[j] for j in order]}


def main(source,alpha):
    with pinned_archive(source) as archive:
        s=Schedule(changed_data(find_json(archive,"/q437-")))
        widths={437:[Fraction(w,s.L) for w in s.widths],
                215:repack(find_json(archive,"/q215-"))}
        verify_exponent(archive,widths,alpha)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Use Python without -O for certificate checks.")
    ap=argparse.ArgumentParser()
    ap.add_argument("source",type=Path)
    ap.add_argument("--alpha",type=Fraction,default=Fraction("0.75807607"))
    args=ap.parse_args()
    main(args.source,args.alpha)
