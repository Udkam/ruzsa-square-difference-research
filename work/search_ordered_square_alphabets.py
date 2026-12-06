"""Find and independently verify ordered nonsquare-residue digit alphabets."""
import argparse
import math
import random
import time


def directed_neighborhoods(m):
    squares = {x*x % m for x in range(m)}
    all_bits = (1 << m) - 1
    initial = sum(1 << i for i in range(m) if i not in squares)
    allowed = [((initial << x) & all_bits) | (initial >> (m-x)) for x in range(m)]
    return squares, allowed


def verify(m, word):
    squares = {x*x % m for x in range(m)}
    assert len(set(word)) == len(word) and all(0 <= x < m for x in word)
    assert all((y-x) % m not in squares for i,x in enumerate(word) for y in word[i+1:])
    return len(word)


def search(m, width, seconds, seed):
    rng = random.Random(seed)
    squares, adj = directed_neighborhoods(m)
    end = time.monotonic()+seconds
    best = [0]
    goal = math.ceil(m**(2*.758075831865-1))
    rounds = 0
    while time.monotonic() < end and len(best) < goal:
        rounds += 1
        # Mutate verified partial schedules as well as building from zero.
        if rounds % 4 and len(best) > 6:
            chosen = sorted(rng.sample(range(1,len(best)), rng.randrange(2,max(3,len(best)*2//3))))
            word = [0]+[best[i] for i in chosen]
        else:
            word = [0]
        mask = adj[0]
        for v in word[1:]:
            mask &= adj[v]
        beam = [(mask,tuple(word))]
        while beam and time.monotonic() < end:
            expansion = {}
            for mask,word in beam:
                bits = mask
                while bits:
                    bit = bits & -bits
                    bits -= bit
                    vertex = bit.bit_length()-1
                    nxt = mask & adj[vertex]
                    if nxt not in expansion:
                        expansion[nxt] = (word,vertex)
            if not expansion:
                break
            noise = max(1, .016*(len(next(iter(beam))[1])+1)**.8)
            selected = sorted(expansion, key=lambda x: x.bit_count() + noise*rng.expovariate(1),reverse=True)[:width]
            beam = [(x,expansion[x][0]+(expansion[x][1],)) for x in selected]
            if len(beam[0][1]) > len(best):
                best = list(beam[0][1])
    verify(m, best)
    print(f"m={m} target={goal} best={len(best)} rounds={rounds} word={best}", flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("modulus", type=int, nargs="+")
    ap.add_argument("--width", type=int, default=28)
    ap.add_argument("--seconds", type=float, default=12)
    ap.add_argument("--seed", type=int, default=271)
    args = ap.parse_args()
    for m in args.modulus:
        search(m, args.width, args.seconds, args.seed)
