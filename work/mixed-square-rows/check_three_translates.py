"""Find the first interval where every largest square-difference-free set contains A+B with |A|=|B|=3."""

from argparse import ArgumentParser
from itertools import combinations
from math import isqrt


def points(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def three_translates(mask, n):
    for a in range(1, n):
        pairs = mask & (mask >> a)
        if pairs.bit_count() < 3:
            continue
        for b in range(a + 1, n):
            starts = pairs & (mask >> b)
            if starts.bit_count() >= 3:
                return (0, a, b), tuple(points(starts))[:3]
    return None


def candidates(n, previous):
    """Enumerate every possible improvement over D(n-1), with both endpoints fixed."""
    forbidden = {r*r for r in range(1, isqrt(n-1)+1)}
    if n == 1:
        yield 1
        return
    if n-1 in forbidden:
        return
    compatible = [sum(1<<j for j in range(n) if i != j and abs(i-j) not in forbidden)
                  for i in range(n)]

    def generate(mask, allowed, missing):
        if missing == 0:
            yield mask
            return
        # A color class in the compatibility graph contains at most one chosen point.
        rest = allowed
        order, colors = [], []
        color = 0
        while rest:
            color += 1
            bucket = rest
            while bucket:
                bit = bucket & -bucket
                v = bit.bit_length()-1
                order.append(v)
                colors.append(color)
                rest ^= bit
                bucket &= rest & ~compatible[v]
        for v, bound in zip(reversed(order), reversed(colors)):
            if bound < missing:
                return
            bit = 1<<v
            allowed ^= bit
            yield from generate(mask|bit, allowed & compatible[v], missing-1)

    yield from generate(1 | (1<<(n-1)), compatible[0] & compatible[n-1], previous-1)


def verify_direct(selected):
    shapes = {}
    for x,y,z in combinations(selected,3):
        offsets = (y-x,z-x)
        shapes.setdefault(offsets,[]).append(x)
    return any(len(starts)>=3 for starts in shapes.values())


def run(limit):
    best = 0
    for n in range(1,limit+1):
        examined = 0
        example = None
        for mask in candidates(n,best):
            examined += 1
            pts = tuple(points(mask))
            proof = three_translates(mask,n)
            assert bool(proof) == verify_direct(pts)
            assert all(isqrt(b-a)**2 != b-a for a,b in combinations(pts,2))
            if proof is None:
                best += 1
                print(f"width={n} capacity={best} avoids=True witness={pts}",flush=True)
                break
            if example is None:
                example = (pts,proof)
        else:
            if examined:
                print(f"first separation width={n} D={best+1} F3={best} "
                      f"extremizers={examined} sample={example}",flush=True)
                return n
    print(f"No separation through {limit}, D={best}.",flush=True)
    return None


def audit_eighteen():
    """Use every subset of the first 18 integers, without coloring or pruning branches."""
    limit = 18
    counts = [[0] * (limit + 1) for _ in range(limit + 1)]
    clear = [[0] * (limit + 1) for _ in range(limit + 1)]
    for mask in range(1, 1 << limit):
        if any(mask & (mask >> square) for square in (1, 4, 9, 16)):
            continue
        width = mask.bit_length()
        size = mask.bit_count()
        found = verify_direct(tuple(points(mask)))
        for n in range(width, limit + 1):
            counts[n][size] += 1
            if not found:
                clear[n][size] += 1
    strict = []
    for n in range(1, limit + 1):
        d = max(size for size, count in enumerate(counts[n]) if count)
        f = max(size for size, count in enumerate(clear[n]) if count)
        if f < d:
            strict.append((n, d, f, counts[n][d], clear[n][f]))
    assert strict == [(18, 8, 7, 1, 10)]
    print(f"Audit of all {1<<limit} subsets; (X, D, F3, extremizers, F3-maximizers): {strict}")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=80)
    parser.add_argument("--audit18", action="store_true", help="also enumerate every subset of I_18")
    args = parser.parse_args()
    run(args.limit)
    if args.audit18:
        audit_eighteen()
