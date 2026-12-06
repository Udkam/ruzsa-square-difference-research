"""Verify the pressure signs, first coefficients, and two-color budget."""

from collections import deque
from fractions import Fraction
from functools import cache

from check_square_matching_rank_budget import independent_subsets, square_edge


def mask_of(points):
    return sum(1 << x for x in points)


def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def interval(lo, hi):
    return ((1 << hi) - 1) ^ ((1 << lo) - 1)


ADJ = tuple(mask_of(y for y in range(26) if square_edge(x, y))
            for x in range(26))


@cache
def polynomial(mask):
    if mask == 0:
        return (1,)
    vertex = max(bits(mask), key=lambda x: (mask & ADJ[x]).bit_count())
    remaining = mask ^ (1 << vertex)
    without = polynomial(remaining)
    with_vertex = (0,) + polynomial(remaining & ~ADJ[vertex])
    return tuple((without[i] if i < len(without) else 0) +
                 (with_vertex[i] if i < len(with_vertex) else 0)
                 for i in range(max(len(without), len(with_vertex))))


def product(left, right):
    result = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] += a * b
    return result


def four_polynomial(left, core, right):
    positive = product(polynomial(left | core | right), polynomial(core))
    negative = product(polynomial(left | core), polynomial(core | right))
    return tuple((positive[i] if i < len(positive) else 0) -
                 (negative[i] if i < len(negative) else 0)
                 for i in range(max(len(positive), len(negative))))


def shortest_bridges(left, core, right):
    starts = list(bits(left))
    todo = deque(starts)
    distance = {x: 0 for x in starts}
    count = {x: 1 for x in starts}
    while todo:
        x = todo.popleft()
        if (right >> x) & 1:
            continue
        for y in bits(ADJ[x] & (core | right)):
            if y not in distance:
                distance[y] = distance[x] + 1
                count[y] = 0
                todo.append(y)
            if distance[y] == distance[x] + 1:
                count[y] += count[x]
    reached = [y for y in bits(right) if y in distance]
    if not reached:
        return None, 0
    length = min(distance[y] for y in reached)
    return length, sum(count[y] for y in reached if distance[y] == length)


def check_first_coefficients():
    counts_by_length = [0] * 5
    for width in range(2, 26):
        for a in range(1, width):
            for b in range(a, width):
                left, core, right = interval(0, a), interval(a, b), interval(b, width)
                length, count = shortest_bridges(left, core, right)
                assert 1 <= length <= 4 and count > 0
                coeff = four_polynomial(left, core, right)
                assert all(c == 0 for c in coeff[:length + 1])
                assert coeff[length + 1] == (-1) ** length * count
                counts_by_length[length] += 1
    return counts_by_length[1:]


def check_two_colors():
    width = 8
    checks = pure_checks = 0
    sets = list(map(mask_of, independent_subsets(0, width)))
    for a in sets:
        for b in sets:
            if a & b:
                continue
            support = a | b
            for lo, hi in ((3, 5), (2, 6), (1, 7)):
                left = support & (1 << (lo - 1))
                right = support & (1 << hi)
                core = support & interval(lo, hi)
                full = left | core | right
                pos = sum(polynomial(full)) * sum(polynomial(core))
                neg = sum(polynomial(left | core)) * sum(polynomial(core | right))
                q_before = Fraction(sum(polynomial(core)), 2 ** (a & core).bit_count())
                q_after = Fraction(sum(polynomial(full)), 2 ** (a & full).bit_count())
                blue_added = (b & (left | right)).bit_count()
                assert max(Fraction(pos, neg), Fraction(neg, pos)) <= (
                    q_before / q_after * 2 ** (2 * blue_added))
                assert Fraction(neg, pos) <= 2 ** blue_added
                checks += 1
                if not left or not right:
                    continue
                sign = 1 if bool(left & a) == bool(right & a) else -1
                assert all(sign * c >= 0 for c in four_polynomial(left, core, right))
                pure_checks += 1
    return checks, pure_checks


if __name__ == "__main__":
    print("complete intervals by first bridge length", check_first_coefficients())
    print("two-color pressure bounds, coefficient signs", check_two_colors())
