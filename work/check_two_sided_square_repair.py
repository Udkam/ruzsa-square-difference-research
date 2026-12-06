"""Independent finite checks of the joint repair formula and the exterior-tip paths."""

from argparse import ArgumentParser
from collections import Counter
from itertools import combinations
from math import isqrt
from random import Random


def subsets(mask):
    sub = mask
    while sub:
        yield sub
        sub = (sub - 1) & mask
    yield 0


def neighbours(rows, mask):
    out = 0
    while mask:
        bit = mask & -mask
        out |= rows[bit.bit_length() - 1]
        mask ^= bit
    return out


def tight_sets(rows, mask):
    out = []
    for sub in subsets(mask):
        nb = neighbours(rows, sub)
        if nb.bit_count() < sub.bit_count():
            return None
        if nb.bit_count() == sub.bit_count():
            out.append((sub, nb))
    return out


def check_joint_supports():
    checked = 0
    for nu, nv, nb in ((1, 2, 2), (2, 2, 1), (2, 3, 2), (3, 3, 1)):
        u, v = (1 << nu) - 1, (1 << nv) - 1
        for graph in range(1 << (nv * (nu + nb))):
            forward = [(graph >> (nv * i)) & v for i in range(nu + nb)]
            backward = [sum(1 << j for j, row in enumerate(forward)
                            if (row >> i) & 1) for i in range(nv)]
            old = tight_sets(forward, u)
            new = tight_sets(backward, v)
            if old is None or new is None:
                continue
            s = max(old, key=lambda pair: pair[0].bit_count())[0]
            t, nt = max(new, key=lambda pair: pair[0].bit_count())
            core = u & ~(s | nt)
            best = min((u & ~(os | nnt)).bit_count() + (tt & nos).bit_count()
                       for os, nos in old for tt, nnt in new)
            assert best == core.bit_count()
            ns = neighbours(forward, s)
            tt = t & ~ns
            nnt = neighbours(backward, tt)
            assert (tt, nnt) in new and not tt & ns and (u & ~(s | nnt)) == core
            if s == t == 0:
                # The already tight-free pair satisfies the exterior separator claim.
                interior = (1 << (nu + nv)) - 1
                boundary = ((1 << nb) - 1) << (nu + nv)
                rows = [row << nu for row in forward[:nu]]
                rows += [(row & u) | ((row & ~u) << nv) for row in backward]
                rows += [row << nu for row in forward[nu:]]
                for cut in range(len(rows)):
                    reachable = boundary & ~(1 << cut)
                    while True:
                        expanded = (reachable | neighbours(rows, reachable)) & ~(1 << cut)
                        if expanded == reachable:
                            break
                        reachable = expanded
                    assert not ((interior & ~(1 << cut)) & ~reachable)
            checked += 1
    print("bipartite unions satisfying both Hall conditions:", checked)


def square(value):
    return isqrt(abs(value)) ** 2 == abs(value)


def check_paths():
    rng = Random(41025)
    for n, m in ((50_000, 18), (200_000, 35), (1_000_000, 60)):
        x = n
        reserved = {x, x + 5, x + 9}
        chosen = {x, x + 5}
        left = [x]
        for i in range(1, m + 1):
            lo, hi = (n // 8, n // 4) if i % 2 else (n // 2, 5 * n // 8)
            direction = 1 if x < lo else -1
            short, far = sorted((abs(lo-x), abs(hi-x)))
            roots = list(range(isqrt(short - 1) + 1, isqrt(far) + 1))
            rng.shuffle(roots)
            for root in roots:
                y = x + direction * root**2
                if any(y + h in reserved for h in (0, 5, 9)):
                    continue
                offsets = (0, 5, 9) if i == m else (0, 5)
                if all(not square(y + h - z) for h in offsets for z in chosen
                       if z != x + h):
                    break
            else:
                raise AssertionError(("no available root", n, i))
            chosen.update(y + h for h in offsets)
            reserved.update(y + h for h in (0, 5, 9))
            left.append(y)
            x = y
        path = left + [left[-1] + 9] + [x + 5 for x in reversed(left)]
        assert len(chosen) == len(path) == 2 * m + 3
        assert [x for x in path if x >= n] == [n, n + 5]
        for i, j in combinations(range(len(path)), 2):
            assert square(path[i] - path[j]) == (j == i + 1)
        old = set(path[1:-1:2])
        whole = set(path[::2])
        assert len(whole) == 1 + len(old)
        assert len({x for x in whole - old if x < n}) == m
        print("true exterior-tip path:", n, m, "forced interior edits")


def check_natural_interval():
    from check_first_square_capacity_increment import clique_search
    old_length, big_length = 92, 121
    assert old_length + isqrt(isqrt(old_length**3)) == big_length
    _, cliques, exists = clique_search(big_length)
    prefix, full = (1 << old_length) - 1, (1 << big_length) - 1
    assert not exists(prefix, 24) and not exists(full, 30)
    hosts = list(cliques(prefix, 23))
    hist = Counter()
    for large in cliques(full, 29):
        pre = large & prefix
        hist[23 - pre.bit_count(), min((pre & ~a).bit_count() for a in hosts)] += 1
    assert len(hosts) == 4 and sum(hist.values()) == 52
    assert min(t for delta, t in hist) == 2 and hist[1, 2] == 4
    assert max(t for delta, t in hist) == 21
    print("complete I_92, I_121; (deficit, nearest old deletions):", sorted(hist.items()))


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--interval", action="store_true")
    args = parser.parse_args()
    check_joint_supports()
    check_paths()
    if args.interval:
        check_natural_interval()
