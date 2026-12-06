"""Exact weighted longest paths in a two-coordinate square of a digit graph."""
from bisect import insort
from collections import defaultdict


def indices(mask):
    while mask:
        bit = mask & -mask
        mask ^= bit
        yield bit.bit_length() - 1


def path_cover(incoming):
    """Remove an edge only if a path of length at least two replaces it."""
    closures = []
    covers = []
    for mask in incoming:
        pending = mask
        reach = mask
        kept = []
        while pending:
            last = pending.bit_length() - 1
            kept.append(last)
            reach |= closures[last]
            pending &= ~(closures[last] | (1 << last))
        closures.append(reach)
        covers.append(kept)
    return covers


def grouped_coordinates(schedule):
    ids, masks, classes, accepts = [], [], [], []
    for k, p in enumerate(schedule.ps):
        words = sorted({point[k] for point in schedule.points})
        names = {word: j for j, word in enumerate(words)}
        ids.append([names[point[k]] for point in schedule.points])
        groups = defaultdict(int)
        for i, name in enumerate(ids[-1]):
            groups[name] |= 1 << i
        masks.append(groups)
        classes.append(len(words))
        squares = {i*i % p for i in range(1, p)}
        active = []
        for word in words:
            successors = 0
            for j, target in enumerate(words):
                first = next(((y-x) % p for x,y in zip(word,target) if x != y), 0)
                if first == 0 or first in squares:
                    successors |= 1 << j
            active.append(successors)
        accepts.append(active)
    return ids, masks, classes, accepts


def exact_span(outer, inner):
    """Return the largest path sum of the unnormalised product widths.

    One row's external information is its unconditional maximum endpoint and,
    for each coordinate and target inner coordinate value, the maximum among
    the earlier endpoints compatible with that target in this coordinate.
    """
    assert outer.ps == inner.ps and len(outer.ps) == 2
    outer_ids, outer_masks, _, _ = grouped_coordinates(outer)
    ids, _, counts, accepts = grouped_coordinates(inner)
    covers = path_cover(inner.incoming)
    # One nonnegative endpoint is encoded per slot; its top bit is always free
    # because the lexicographic baseline fits in [0,outer.L*inner.L].
    slot_bytes = ((outer.L * inner.L).bit_length() + 8) // 8
    bits = 8 * slot_bytes
    low = (1 << bits) - 1
    high = [sum(1 << (bits*j + bits-1) for j in range(m)) for m in counts]
    def pack(values):
        return int.from_bytes(b"".join(v.to_bytes(slot_bytes, "little") for v in values), "little")
    def unpack(packed, m):
        buf = packed.to_bytes(slot_bytes*m, "little")
        return [int.from_bytes(buf[j:j+slot_bytes], "little") for j in range(0,len(buf),slot_bytes)]
    def component_max(x, y, upper):
        # Each slot of ((x|upper)-y) has its high bit iff x_j >= y_j.
        high_bits = ((x | upper) - y) & upper
        selected = (high_bits >> (bits-1)) * low
        return y ^ ((x ^ y) & selected)

    n = len(inner.points)
    ranked = []
    summaries = [[], []]
    for a, incoming in enumerate(outer.incoming):
        restricted = [incoming & outer_masks[k][outer_ids[k][a]] for k in (0,1)]
        assert restricted[0] & restricted[1] == 0
        generic = incoming ^ restricted[0] ^ restricted[1]
        unconditional = next((e for e,bit in reversed(ranked) if bit & generic), 0)
        thresholds = []
        for k in (0,1):
            best = 0
            for b in indices(restricted[k]):
                best = component_max(best, summaries[k][b], high[k])
            thresholds.append(unpack(best, counts[k]))
        local = [0]*n
        maxima = [[0]*m for m in counts]
        for t, predecessors in enumerate(covers):
            x, y = ids[0][t], ids[1][t]
            first = max(unconditional, thresholds[0][x], thresholds[1][y])
            for u in predecessors:
                if local[u] > first:
                    first = local[u]
            end = first + outer.widths[a] * inner.widths[t]
            local[t] = end
            if end > maxima[0][x]:
                maxima[0][x] = end
            if end > maxima[1][y]:
                maxima[1][y] = end
        row_max = max(local)
        assert row_max <= outer.L * inner.L
        insort(ranked, (row_max, 1 << a))
        for k in (0,1):
            values = [0]*counts[k]
            missing = (1 << counts[k]) - 1
            for j in sorted(range(counts[k]), key=maxima[k].__getitem__, reverse=True):
                hits = missing & accepts[k][j]
                missing ^= hits
                for v in indices(hits):
                    values[v] = maxima[k][j]
                if not missing:
                    break
            assert missing == 0
            summaries[k].append(pack(values))
    return ranked[-1][0]
