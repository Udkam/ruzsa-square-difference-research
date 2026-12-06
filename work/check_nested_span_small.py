"""Compare compressed longest paths with explicit edges of the full concatenated graph."""
import random
import sys
from pathlib import Path

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"research"))
from exchanged_interval_bound import changed_data
from nested_interval_bound import Schedule,pinned_archive
from nested_path_span import exact_span
from verify_interval_repacking import find_json


def brute(left,right):
    words = [(tuple(a[0])+tuple(b[0]),tuple(a[1])+tuple(b[1]))
             for a in left.points for b in right.points]
    weights = [a*b for a in left.widths for b in right.widths]
    square = [{i*i%p for i in range(1,p)} for p in left.ps]
    def edge(a,b):
        for axis,p in enumerate(left.ps):
            d = next(((y-x)%p for x,y in zip(a[axis],b[axis]) if x!=y),0)
            if d and d not in square[axis]:
                return False
        return a!=b
    ends=[]
    for i,b in enumerate(words):
        maximum=0
        for j,a in enumerate(words):
            if edge(a,b):
                assert j<i
                maximum=max(maximum,ends[j])
        ends.append(maximum+weights[i])
    return max(ends)


if __name__=="__main__":
    rng=random.Random(230019)
    with pinned_archive(Path(sys.argv[1])) as archive:
        data=changed_data(find_json(archive,"/q437-"))
    pts=data["points"]
    def sample(count,axis):
        ref=rng.choice(pts)[axis]
        tied=[i for i,s in enumerate(pts) if s[axis]==ref]
        present=set(rng.sample(tied,min(len(tied),count//2+1)))
        while len(present)<count:
            present.add(rng.randrange(len(pts)))
        return Schedule({"primes":[19,23],"points":[pts[i] for i in sorted(present)],
                         "width_numerators":[rng.randrange(1,200) for i in present]})
    for j in range(32):
        a=sample(1+j%10,j%2)
        b=sample(2+j%7,(j//2)%2)
        assert brute(a,b)==exact_span(a,b)
    print("32 direct ordered-pair checks passed for compressed longest paths")
