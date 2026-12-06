"""Look for outward extensions when two published multi-prime schedules are nested."""
from pathlib import Path
from math import lcm,log
from collections import defaultdict
import sys,base64,re,zipfile,io,json
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'research'))
from verify_interval_repacking import incoming,earliest,find_json,ARCHIVE_HASH
from hashlib import sha256
from fractions import Fraction


def datafile(src,key):
    raw=base64.b64decode(re.search(r'PAYLOAD\s*=\s*"""(.*?)"""',src.read_text(encoding='utf8'),re.S)[1])
    assert sha256(raw).hexdigest()==ARCHIVE_HASH
    return find_json(zipfile.ZipFile(io.BytesIO(raw)),key)


def grouped_masks(points):
    mp=[defaultdict(int) for _ in range(2)]
    for i,point in enumerate(points):
        for k,word in enumerate(point):
            mp[k][tuple(word)] |= 1<<i
    return [[mp[k][tuple(p[k])] for p in points] for k in range(2)]


def accepts(x,y,p):
    for i,j in zip(x,y):
        if i!=j:return (j-i)%p in squares[p]
    return True


def first_for_masks(masks,values,cap):
    answer=[cap]*len(masks); left=(1<<len(masks))-1
    for b in sorted(range(len(masks)),key=values.__getitem__):
        use=left&masks[b];left^=use
        while use:
            bit=use&-use;use-=bit;answer[bit.bit_length()-1]=values[b]
    return answer


def test(src,key,reverse=False):
    global squares
    data=datafile(src,key);pts=data['points'];ps=data['primes']
    squares={p:{i*i%p for i in range(1,p)} for p in ps}
    inc=incoming(pts,ps,1)
    # Normalize all weights to the actual longest path.
    ws=data['width_numerators'];ls=earliest(inc,ws)
    R=max(a+b for a,b in zip(ws,ls));n=len(pts)
    if reverse:
        oldls=ls;ls=[R-a-b for a,b in zip(oldls,ws)]
    if reverse:
        # For a reflected inner schedule swap all coordinates (sign), then restore topological order.
        pts=[[tuple((-v)%p for v in w) for w,p in zip(point,ps)] for point in reversed(pts)]
        ws=ws[::-1];ls=ls[::-1]
        inc=incoming(pts,ps,1)
    end=[l+w for l,w in zip(ls,ws)]
    term=((1<<n)-1)
    for mask in inc:term &=~mask
    T=[i for i in range(n) if (term>>i)&1]
    tags=grouped_masks(pts)
    incoming_types=[[m & ~tags[0][i] & ~tags[1][i] for i,m in enumerate(inc)]]
    for k in range(2):
        incoming_types.append([m&tags[k][i] for i,m in enumerate(inc)])
    full=first_for_masks(incoming_types[0],[l*R for l in ls],R**2)
    print("vertices",n,"terminals",len(T),"potential outer boundaries",sum(z>e*R for z,e in zip(full,end)),flush=True)
    f=.02649832380152 if ps[0]==5 else .06811505925836
    z=sum((w/R)**f for w in ws)
    gain=0;count=0;ex=0;rat=0;examples=[]
    for t in T:
        caps=list(full)
        for k in range(2):
            first=min(ls[j] for j in range(n) if accepts(pts[t][k],pts[j][k],ps[k]))
            a=first_for_masks(incoming_types[k+1],[l*R+w*first for l,w in zip(ls,ws)],R**2)
            caps=[min(v,u) for v,u in zip(caps,a)]
        for i,v in enumerate(caps):
            base=ls[i]*R+ws[i]*end[t]
            delta=v-base
            if delta<=0:continue
            orig=ws[i]*ws[t]
            gain+=((orig+delta)/R**2)**f-(orig/R**2)**f
            count+=1
            if delta>R*max(0,R-end[t])*ws[i]/R:ex+=1
            if delta/orig>rat:rat=delta/orig
            if len(examples)<4:examples.append((i,t,delta/orig))
    print(ps,'reversed',reverse,'Z',z,'extra',count,'ratio',gain/z**2,'boundary',ex,'maxrel',rat,'examples',examples,flush=True)

if __name__=='__main__':test(Path(sys.argv[1]),sys.argv[2],len(sys.argv)>3)
