"""Search for a modular alphabet with a positive interval moment at fixed exponent."""
import argparse
import math
import random
import time
from search_ordered_square_alphabets import directed_neighborhoods, verify


def ranked(m, squares, word):
    # The forward order excludes squares. The reverse square edges determine ranks.
    height = []
    for j,b in enumerate(word):
        height.append(1+max((height[i] for i,a in enumerate(word[:j])
                             if (a-b) % m in squares), default=0))
    return max(height)


def insert(m, squares, word, x):
    lower, upper = 0, len(word)
    for i,z in enumerate(word):
        if (z-x) % m in squares:
            lower = max(lower,i+1)
        if (x-z) % m in squares:
            upper = min(upper,i)
        if lower > upper:
            return None
    return (lower,upper)


def test(m,seconds,seed):
    if any(m % (j*j) == 0 for j in range(2,math.isqrt(m)+1)):
        raise ValueError("The scalar contribution formula requires a squarefree modulus.")
    rng = random.Random(seed)
    squares,_ = directed_neighborhoods(m)
    end = time.monotonic()+seconds
    best = []
    frontier = []
    best_gain = -float("inf")
    step = 0
    while time.monotonic()<end:
        step += 1
        if not frontier or step%10==0:
            word = [0]
        else:
            word = list(rng.choice(frontier)[2])
            for _ in range(rng.randint(1,max(2,len(word)//3))):
                word.pop(rng.randrange(len(word)))
        rest = list(set(range(m))-set(word))
        rng.shuffle(rest)
        for x in rest:
            slots=insert(m,squares,word,x)
            if slots is not None:
                word.insert(rng.randint(*slots),x)
        h=ranked(m,squares,word)
        gain=(math.log(len(word))-(2*.758075831865-1)*math.log(m))/math.log(max(h,2))
        val=(gain,rng.random(),tuple(word))
        if not frontier or len(frontier)<12 or gain>frontier[-1][0]:
            frontier.append(val)
            frontier.sort(reverse=True)
            del frontier[12:]
        if gain>best_gain:
            best_gain = gain
            best = word
    verify(m,best)
    print(f"m={m} len={len(best)} height={ranked(m,squares,best)} gain={best_gain:.7f} "
          f"rounds={step} word={best}",flush=True)


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("modulus",nargs="+",type=int)
    ap.add_argument("--seconds",type=float,default=6)
    ap.add_argument("--seed",type=int,default=983)
    args=ap.parse_args()
    for m in args.modulus:
        test(m,args.seconds,args.seed)
