"""Exact transitive subtournament test for requested lengths; affine symmetry fixes a pair."""
from math import ceil, isqrt, log

def search(p, target):
    squares = {i*i % p for i in range(p)}
    successors = [sum(1<<j for j in range(p) if (j-i)%p not in squares) for i in range(p)]
    prefix = [0,p-1]
    visits = 0
    def visit(candidates):
        nonlocal visits
        visits += 1
        if len(prefix) == target:
            return list(prefix)
        if len(prefix)+candidates.bit_count() < target:
            return
        mask = candidates
        while mask:
            bit = mask & -mask
            mask -= bit
            x = bit.bit_length()-1
            prefix.append(x)
            code = visit(candidates & successors[x])
            if code: return code
            prefix.pop()
    answer = visit(successors[0] & successors[p-1])
    return answer,visits

if __name__=="__main__":
    import sys
    alpha = .758075831865
    for p in map(int,sys.argv[1:]):
        target = ceil(p**(2*alpha-1))
        answer,n = search(p,target)
        print(p,target,answer,n,flush=True)
