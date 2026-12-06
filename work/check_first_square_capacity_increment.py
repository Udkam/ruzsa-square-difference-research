"""At the first size jump, test whether an exact old support can yield a gain."""

from collections import Counter
from functools import lru_cache
from math import isqrt


def clique_search(limit):
    adjacency = [sum(1 << j for j in range(limit)
                     if j != i and isqrt(abs(i-j))**2 != abs(i-j))
                 for i in range(limit)]

    def colour_bounds(mask):
        order, bounds = [], []
        bound = 0
        while mask:
            bound += 1
            available = mask
            while available:
                bit = available & -available
                i = bit.bit_length() - 1
                order.append(i)
                bounds.append(bound)
                mask ^= bit
                available &= ~bit & ~adjacency[i]
        return order, bounds

    def cliques(mask, remaining, chosen=0):
        if remaining == 0:
            yield chosen
            return
        if mask.bit_count() < remaining:
            return
        order, bounds = colour_bounds(mask)
        for i, bound in zip(reversed(order), reversed(bounds)):
            if bound < remaining:
                return
            bit = 1 << i
            yield from cliques(mask & adjacency[i], remaining - 1, chosen | bit)
            mask ^= bit

    @lru_cache(maxsize=4096)
    def extendable(mask, target):
        return target <= 0 or next(cliques(mask, target), None) is not None

    return adjacency, cliques, extendable


def first_jumps(limit):
    adjacency, cliques, extendable = clique_search(limit)
    old_size, last_jump = 1, 1
    for n in range(2, limit + 1):
        if not adjacency[0] & (1 << (n-1)):
            continue
        full = (1 << n) - 1
        ends = 1 | (1 << (n-1))
        candidates = full & adjacency[0] & adjacency[n-1]
        if not extendable(candidates, old_size-1):
            continue
        missing = set(range(last_jump, n))
        seen = 0
        for big in cliques(candidates, old_size-1, ends):
            seen += 1
            for length in tuple(missing):
                prefix = (1 << length) - 1
                inside = big & prefix
                available = prefix
                sub = inside
                while sub:
                    bit = sub & -sub
                    available &= adjacency[bit.bit_length()-1]
                    sub ^= bit
                if extendable(available, old_size-inside.bit_count()):
                    missing.remove(length)
            if not missing:
                break
        yield n, old_size+1, seen, sorted(missing)
        old_size += 1
        last_jump = n


def verify_counterexample():
    adj, cliques, exists = clique_search(97)
    natural_host = {4,6,9,11,14,16,19,21,24,26}
    owners = [11,19,4,14,6,16,24,9,26,11,21]
    assert not exists((1 << 27)-1,11) and not exists((1 << 38)-1,13)
    assert exists((1 << 38)-1,12)
    assert all(adj[i] & (1 << j) for i in natural_host for j in natural_host if i != j)
    assert all(a in natural_host and not (adj[y] & (1 << a)) for y,a in enumerate(owners,27))
    assert all(not (adj[y] & (1 << z)) for y in range(27,38) for z in range(27,y)
               if owners[y-27] == owners[z-27])
    big = (1 << 97) - 1
    assert not exists(big, 25)
    all_big = list(cliques(big, 24))
    assert len(all_big) == 13
    for length in (92, 93, 94):
        prefix = (1 << length) - 1
        assert not exists(prefix, 24)
        count = 0
        valid = [mask << length for mask in range(1, 1 << (97 - length))
                 if all(adj[length+i] & (1 << (length+j))
                        for i in range(97-length) for j in range(i)
                        if (mask >> i) & 1 and (mask >> j) & 1)]
        degrees = Counter()
        old_hosts = []
        for host in cliques(prefix, 23):
            old_hosts.append(host)
            if length == 92:
                rows = ((11,84,13,86,32), (28,57,13,46,15))
                assert any(all((host & (1 << a)) and not (adj[y] & (1 << a))
                               for y,a in enumerate(row,92)) for row in rows)
            count += 1
            free_costs = []
            for subset in valid:
                rest, survivors = subset, host
                while rest:
                    bit = rest & -rest
                    survivors &= adj[bit.bit_length()-1]
                    rest ^= bit
                free_costs.append(host.bit_count()-survivors.bit_count()-subset.bit_count())
            assert min(free_costs) >= 0
            degrees[min(free_costs)] += 1
        assert count == {92: 4, 93: 18, 94: 100}[length]
        restricted = Counter((full & prefix).bit_count() for full in all_big)
        assert restricted == {22: 13}
        assert all((full & ~prefix) == (1 << 94) | (1 << 96) for full in all_big)
        needed = Counter(min(((full & prefix) & ~host).bit_count() for host in old_hosts)
                         for full in all_big)
        expected = {11: 2, 12: 6, 13: 4, 16: 1} if length == 92 else {9: 3, 10: 6, 11: 4}
        assert needed == expected
        print('I', length, 'hosts', count, 'legal outside subsets',len(valid),
              'least cost minus size',sorted(degrees.items()), 'large prefix sizes',sorted(restricted.items()),
              'insertions to nearest exact prefix',sorted(needed.items()))
    witness = all_big[0]
    print('97 witness', [i for i in range(97) if witness >> i & 1])


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        limit = int(sys.argv[1])
        records = []
        for record in first_jumps(limit):
            records.append(record)
            print(*record, flush=True)
        if limit >= 121:
            assert max(k for n,k,_,_ in records if n <= 121) == 29
            adj, cliques, exists = clique_search(121)
            prefix = (1 << 92) - 1
            exterior = ((1 << 29) - 1) << 92
            gains = Counter()
            for old in cliques(prefix, 23):
                gains[next(k for k in range(6,-1,-1) if exists(old | exterior,23+k))] += 1
            assert gains == {4: 3, 5: 1}
            print('L=92, natural width=29, all-optimum gain=6, exact-host gains', sorted(gains.items()))
    else:
        verify_counterexample()
