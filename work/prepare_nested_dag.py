"""Emit compact, exact binary input for the nested longest-path experiment."""
from pathlib import Path
from array import array
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"research"))
from nested_interval_bound import pinned_archive,find_json,Schedule

root=Path(__file__).resolve().parents[1]
with pinned_archive(root/"work/naslund-5a83f417.tex") as z:
    data=find_json(z,"/q437-")
if "--exchanged" in sys.argv:
    from exchanged_interval_bound import changed_data
    data=changed_data(data)
s=Schedule(data)
n=len(s.points)
words=[sorted(set(x[k] for x in s.points)) for k in (0,1)]
ids=[{word:i for i,word in enumerate(group)} for group in words]
classes=[[group[x[k]] for x in s.points] for k,group in enumerate(ids)]
out=(root/"work/nested_dag_graph.bin").open("wb")
def ints(v):array("I",v).tofile(out)
def lists(v):
    for row in v:
        ints([len(row)])
        ints(row)
def indices(mask):
    while mask:
        b=mask&-mask
        yield b.bit_length()-1
        mask^=b
ints([n,*map(len,words)])
array("Q",s.widths).tofile(out)
for cl in classes:ints(cl)
for k,p in enumerate(s.ps):
    Q={d*d%p for d in range(1,p)}
    lists([[i for i,x in enumerate(words[k]) if next(((b-a)%p in Q for a,b in zip(x,y) if a!=b),True)]
           for y in words[k]])
closure=[]
covers=[]
for mask in s.incoming:
    hit=mask
    reach=mask
    cover=[]
    while hit:
        j=hit.bit_length()-1
        cover.append(j)
        reach|=closure[j]
        hit&=~(closure[j]|1<<j)
    covers.append(cover)
    closure.append(reach)
lists(covers)
lists([list(indices(m)) for m in s.incoming])
out.close()
print("classes",list(map(len,words)),"covers",sum(map(len,covers)),"R",s.L)
