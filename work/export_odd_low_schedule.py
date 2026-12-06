"""Export the pinned low CRT words and a feasible integer interval schedule."""
import argparse
import base64
import hashlib
import io
import math
import re
import sys
import zipfile
from pathlib import Path

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"research"))
from verify_interval_repacking import ARCHIVE_HASH, earliest, find_json, incoming, repack


def main(source,q,path):
    payload=base64.b64decode(re.search(r'PAYLOAD\s*=\s*"""(.*?)"""',source.read_text(encoding='utf-8'),re.S)[1])
    assert hashlib.sha256(payload).hexdigest()==ARCHIVE_HASH
    with zipfile.ZipFile(io.BytesIO(payload)) as f:
        data=find_json(f,f'/q{q}-')
    # The source denominator bounds initial integer endpoints below 2^63.
    pts=data["points"]
    widths=data["width_numerators"]
    inc=incoming(pts,data["primes"],1)
    starts=earliest(inc,widths)
    den=data["width_denominator"]
    assert max(a+b for a,b in zip(starts,widths))<=den
    p,r=data["primes"]
    dep=[len(a) for a in pts[0]]
    with path.open('w',encoding='utf-8') as f:
        print(p,r,*dep,len(pts),den,file=f)
        for (a,b),t,w in zip(pts,starts,widths):
            x=sum(z*p**k for k,z in enumerate(a))
            y=sum(z*r**k for k,z in enumerate(b))
            print(x,y,t,t+w,file=f)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('source',type=Path)
    ap.add_argument('q',type=int)
    ap.add_argument('output',type=Path)
    args=ap.parse_args()
    main(args.source,args.q,args.output)
