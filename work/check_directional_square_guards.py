"""Check the residue covering and selected actual forward square-root windows."""

from itertools import product
from math import isqrt, lcm


def allowed_roots(target, shifts, primes, squares):
    return [
        r for r in range(lcm(*primes))
        if all((target-c-r*r)%p not in squares[p] for p,c in zip(primes,shifts))
    ]


if __name__ == "__main__":
    primes = (7,11)
    modulus = lcm(*primes)
    squares = {p:{t*t%p for t in range(p)} for p in primes}
    cases = 0
    for phases in product(*(range(p) for p in primes)):
        for y in range(modulus):
            assert allowed_roots(y,phases,primes,squares)
            cases += 1

    length = 10**40
    width = 10**30
    band = width//92
    left,right = length-3*band//4,length-band//2
    for j in range(601):
        y = length+4+min(width-1,j*width//600)
        lower,upper = isqrt(y-right-1)+1,isqrt(y-left)
        phase = allowed_roots(y,(1,2),primes,squares)[0]
        first = lower+(phase-lower)%modulus
        last = upper-(upper-phase)%modulus
        assert last>=first
        for root in (first,last):
            x = y-root*root
            assert left<=x<=right and (x-1)%7 not in squares[7] and (x-2)%11 not in squares[11]
        assert (last-first)//modulus+1>=(upper-lower+1)//modulus
    print(f"{cases} exact CRT residue checks and 601 integer square-root windows")
