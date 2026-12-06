"""Verify the single-prefix obstruction and the two-prefix repair examples."""

from collections import Counter
from functools import cache
from math import isqrt


def verify(prefix=23, width=15):
    total = prefix + width
    prefix_mask = (1 << prefix) - 1
    full_mask = (1 << total) - 1
    exterior = full_mask ^ prefix_mask
    squares = {r * r for r in range(1, isqrt(total - 1) + 1)}
    neighbors = [sum(1 << j for j in range(total) if abs(i - j) in squares)
                 for i in range(total)]

    @cache
    def capacity(mask):
        if not mask:
            return 0
        bit = mask & -mask
        rest = mask ^ bit
        return max(capacity(rest), 1 + capacity(rest & ~neighbors[bit.bit_length() - 1]))

    def largest_sets(mask):
        if not mask:
            yield 0
            return
        bit = mask & -mask
        rest = mask ^ bit
        allowed = rest & ~neighbors[bit.bit_length() - 1]
        if capacity(rest) == capacity(mask):
            yield from largest_sets(rest)
        if 1 + capacity(allowed) == capacity(mask):
            for subset in largest_sets(allowed):
                yield bit | subset

    def points(mask):
        return [j for j in range(total) if (mask >> j) & 1]

    extensions = Counter(capacity(a | exterior) for a in largest_sets(prefix_mask))
    restrictions = Counter((a & prefix_mask).bit_count() for a in largest_sets(full_mask))
    witness = next(a for a in largest_sets(full_mask)
                   if (a & prefix_mask).bit_count() == max(restrictions))
    print('D(prefix), D(width), D(total):', capacity(prefix_mask), capacity(exterior), capacity(full_mask))
    print('Exact prefix supports by best union capacity:', sorted(extensions.items()))
    print('Exact total supports by prefix size:', sorted(restrictions.items()))
    print('Optimum with largest prefix:', points(witness))
    assert capacity(prefix_mask) == 10 and capacity(full_mask) == 12
    assert max(extensions) == 11
    if (prefix, width) == (28, 10):
        def mask_of(points):
            return sum(1 << x for x in points)

        first = mask_of([4, 7, 9, 12, 14, 17, 19, 22, 24, 27])
        second = mask_of([0, 3, 5, 8, 10, 13, 15, 18, 20, 23])
        union = first | second
        assert capacity(first) == capacity(second) == capacity(prefix_mask)
        assert sum(extensions.values()) == 16 and sum(restrictions.values()) == 6
        assert capacity(union | exterior) == 12
        exterior_sets = [[28, 30, 33, 35], [29, 32, 34, 37]]
        survivors = []
        for outside in exterior_sets:
            assert capacity(mask_of(outside)) == len(outside) == 4
            allowed = union
            for y in outside:
                allowed &= ~neighbors[y]
            survivors.append(allowed)

        @cache
        def double_weight(mask):
            if not mask:
                return 0
            bit = mask & -mask
            rest = mask ^ bit
            weight = sum(bool(bit & allowed) for allowed in survivors)
            return max(double_weight(rest), weight + double_weight(rest & ~neighbors[bit.bit_length() - 1]))

        preselected = double_weight(union) + 8
        adaptive = sum(capacity(allowed) for allowed in survivors) + 8
        assert (preselected, adaptive) == (20, 22)
        print('Best preselected and adaptive mean sizes:', preselected / 2, adaptive / 2)


if __name__ == '__main__':
    verify()
    verify(28, 10)
