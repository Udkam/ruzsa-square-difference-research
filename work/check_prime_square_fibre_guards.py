from collections import Counter
from functools import cache
from itertools import islice
from math import isqrt


def is_square_gap(gap):
    return gap > 0 and isqrt(gap) ** 2 == gap


def adjacency(n):
    return [sum(1 << y for y in range(n) if is_square_gap(abs(x - y))) for x in range(n)]


def exact_hosts(n, limit):
    neighbours = adjacency(n)

    @cache
    def capacity(mask):
        if not mask:
            return 0
        bit = mask & -mask
        x = bit.bit_length() - 1
        rest = mask ^ bit
        return max(capacity(rest), 1 + capacity(rest & ~neighbours[x]))

    def optima(mask):
        if not mask:
            yield ()
            return
        bit = mask & -mask
        x = bit.bit_length() - 1
        rest = mask ^ bit
        if capacity(rest) == capacity(mask):
            yield from optima(rest)
        kept = rest & ~neighbours[x]
        if 1 + capacity(kept) == capacity(mask):
            for more in optima(kept):
                yield (x,) + more

    full = (1 << n) - 1
    return capacity(full), list(islice(optima(full), limit))


@cache
def independent_subsets(width):
    neighbours = adjacency(width)

    def enumerate_sets(mask):
        if not mask:
            yield ()
            return
        bit = mask & -mask
        x = bit.bit_length() - 1
        more = mask ^ bit
        yield from enumerate_sets(more)
        for rest in enumerate_sets(more & ~neighbours[x]):
            yield (x,) + rest

    return list(enumerate_sets((1 << width) - 1))


def matching_size(menu, guards):
    matched = {}

    def augment(y, seen):
        for a in guards[y] - seen:
            seen.add(a)
            if a not in matched or augment(matched[a], seen):
                matched[a] = y
                return True
        return False

    for y in menu:
        augment(y, set())
    return len(matched)


def check_host(n, width, old):
    window = set(range(n, n + width))
    menus = [tuple(n + x for x in y) for y in independent_subsets(width)]
    guards = {y: {a for a in old if is_square_gap(y - a)} for y in window}
    zero = {y for y in window if not guards[y]}
    zero_capacity = max(len(y) for y in menus if set(y) <= zero)
    roots = isqrt(n + width - 1)
    seen = set()
    summed_excess = 0
    checks = 0
    ranks = {y: matching_size(y, guards) for y in menus}
    rank_losses = Counter()
    for p in (3, 5, 7, 11):
        step = p * p
        if step <= 2 * roots:
            continue
        eligible = {y for y in window if all((y - a) % step == 0 for a in guards[y])}
        exceptional = eligible - zero
        assert not (seen & exceptional)
        seen |= exceptional
        best = 0
        joint = 0
        for phase in {y % step for y in window}:
            fibre = {y for y in window if y % step == phase}
            for a in old:
                if a % step != phase:
                    assert sum(a in guards[y] for y in fibre) <= 1
            available = [y for y in menus if set(y) <= fibre]

            def score(y):
                return len(y) - len(set().union(*(guards[x] for x in y)))

            gain = max(map(score, available))
            screened = max(score(y) for y in available if set(y) <= eligible)
            base = max(len(y) for y in available if set(y) <= zero)
            assert gain == screened
            assert base <= gain <= base + len(fibre & exceptional)
            best += gain - base
        assert best <= len(exceptional)
        summed_excess += best
        off_fibre = {y: {a for a in guards[y] if (y - a) % step} for y in window}
        for y in menus:
            by_guard = {}
            for point in y:
                for a in guards[point]:
                    by_guard.setdefault(a, set()).add(point % step)
            reuse = sum(len(residues) - 1 for residues in by_guard.values())
            gain = len(y) - len(by_guard)
            assert gain <= zero_capacity + len(exceptional) + reuse
            loss = ranks[y] - matching_size(y, off_fibre)
            assert loss >= 0
            rank_losses[y] += loss
            joint = max(joint, gain)
            checks += 1
        if n == 31 and p == 5:
            assert joint == 1 and zero_capacity == 0 and best == 0
    assert summed_excess <= len(window - zero)
    assert all(rank_losses[y] <= ranks[y] for y in menus)
    return checks


if __name__ == "__main__":
    hosts = 0
    checks = 0
    for n in range(3, 30):
        capacity, exact = exact_hosts(n, limit=6)
        for old in exact:
            assert len(old) == capacity
            for width in {2, min(n, 6), min(n, 11), min(n, 14)}:
                checks += check_host(n, width, old)
                hosts += 1
    mixed = (0, 2, 8, 10, 13, 15, 20, 23, 28, 30)
    assert exact_hosts(31, limit=1)[0] == len(mixed) == 10
    assert all(not is_square_gap(y - x) for x in mixed for y in mixed)
    checks += check_host(31, 9, mixed)
    print(f"Exact old host and tail width cases: {hosts + 1}")
    print(f"Legal menu and prime checks: {checks}")
    print("Exact mixed-fibre gain at L=31, H=9, p=5: 1")
