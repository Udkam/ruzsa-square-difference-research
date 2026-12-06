"""Check both translated and rejoined windows on genuine square-difference graph optima."""

from collections import Counter
from math import isqrt

from check_first_square_capacity_increment import clique_search


def match(left, right, adjacent):
    owners = {}

    def augment(x, visited):
        for y in right:
            if y in visited or not adjacent(x, y):
                continue
            visited.add(y)
            if y not in owners or augment(owners[y], visited):
                owners[y] = x
                return True
        return False

    return sum(augment(x, set()) for x in left)


def fewest_ordered_pieces(points, hosts, length, horizon):
    """Cover an exact smaller host by disjoint source intervals, each reversible."""
    best = length + 1
    possible_shifts = (1 << (horizon+1)) - 1
    for host in hosts:
        # shifts[t][u] lists all s such that the target [t,u) can be read from
        # the source [t+s,u+s) in either direction, retaining all required points.
        shifts = [[0]*(length+1) for _ in range(length)]
        for t in range(length):
            forward = possible_shifts
            reverse = possible_shifts
            for u in range(t+1,length+1):
                if host >> (u-1) & 1:
                    forward &= points >> (u-1)
                # A changed right endpoint moves the reflected earlier template
                # one unit right. Keep unbounded origins here before clipping.
                if u == t+1:
                    reverse = (1 << (horizon+length+1))-1
                else:
                    reverse >>= 1
                if host >> (u-1) & 1:
                    reverse &= points >> t
                shifts[t][u] = forward | (reverse & possible_shifts)
        earliest = [0]+[horizon+1]*length
        for count in range(1,best):
            updated = [horizon+1]*(length+1)
            for t, prior_shift in enumerate(earliest[:-1]):
                if prior_shift > horizon:
                    continue
                for u in range(t+1,length+1):
                    candidates = shifts[t][u] >> prior_shift
                    if candidates:
                        delta = (candidates & -candidates).bit_length()-1
                        updated[u] = min(updated[u],prior_shift+delta)
            if updated[length] <= horizon:
                best = count
                break
            if min(updated) > horizon:
                break
            earliest = updated
    return best if best <= length else None


def monotone_embedding(points, host, length, horizon):
    shift = 0
    for a in range(length):
        if host >> a & 1:
            while shift <= horizon and not (points >> (a+shift) & 1):
                shift += 1
    return shift <= horizon


def verify_pieces_small():
    # Directly enumerate every placement and orientation of every part.
    from functools import lru_cache
    length, horizon = 4, 2
    for host in range(1 << length):
        for points in range(1 << (length+horizon)):
            @lru_cache(maxsize=None)
            def solve(t, origin):
                if t == length:
                    return 0
                best = length+1
                for u in range(t+1,length+1):
                    for shift in range(origin,horizon+1):
                        required = [a for a in range(t,u) if host >> a & 1]
                        if (all(points >> (a+shift) & 1 for a in required)
                                or all(points >> (t+u-1-a+shift) & 1 for a in required)):
                            best = min(best,1+solve(u,shift))
                return best
            expected = solve(0,0)
            assert fewest_ordered_pieces(points,[host],length,horizon) == (
                expected if expected <= length else None)


def run(width, size, first_span, length=92):
    adjacency, cliques, _ = clique_search(width)
    horizon = width - length
    restricted = (1 << length) - 1
    hosts = list(cliques(restricted & adjacency[0] & adjacency[91], 21, 1 | (1 << 91)))
    assert len(hosts) == 4
    histogram = Counter()
    translated_sizes = Counter()
    pieces = Counter()
    monotone = Counter()
    squared = {k*k for k in range(1,isqrt(width)+1)}
    for span in range(first_span,width+1):
        if not adjacency[0] & (1 << (span-1)):
            continue
        ends = 1 | (1 << (span-1))
        interior = adjacency[0] & adjacency[span-1] & ((1 << span)-1)
        for anchored in cliques(interior,size-2,ends):
            for shift in range(width-span+1):
                points = anchored << shift
                xvals = [x for x in range(width) if points >> x & 1]
                prefixes = [(points >> t) & restricted for t in range(horizon+1)]
                best_size = max(prefix.bit_count() for prefix in prefixes)
                nearest = min((prefix & ~host).bit_count() for host in hosts for prefix in prefixes)
                left = [x for x in xvals if x < horizon]
                right = [y for y in xvals if y >= length]
                longest = match(left,right,lambda x,y: y-x >= length)
                assert longest == size-best_size
                def gap_cost(t):
                    lpart = [x for x in xvals if x < t]
                    rpart = [y for y in xvals if y >= t+horizon]
                    return size-len(lpart)-len(rpart) + match(
                        lpart,rpart,lambda x,y: y-x-horizon in squared)
                seam = min(gap_cost(t) for t in range(length+1))
                histogram[best_size,nearest,size-seam] += 1
                pieces[fewest_ordered_pieces(points,hosts,length,horizon)] += 1
                monotone[any(monotone_embedding(points,h,length,horizon) for h in hosts)] += 1
                translated_sizes.update(prefix.bit_count() for prefix in prefixes)
    print(f'W={width} L={length} #maxima={sum(histogram.values())}',flush=True)
    print('translations by size',sorted(translated_sizes.items()),flush=True)
    print('(best window, closest number of new positions, best single splice)',sorted(histogram.items()),flush=True)
    print('minimum ordered reversible pieces',sorted(pieces.items(),key=lambda item: item[0] or width),flush=True)
    print('monotone arbitrary deletion recovers a maximum',sorted(monotone.items()),flush=True)
    return histogram


if __name__ == '__main__':
    verify_pieces_small()
    for case in ((97,24,97),(121,29,120)):
        run(*case)
