"""Exact inverse-rank prefix closures and local-rank integer supports."""

from fractions import Fraction
from math import isqrt

from check_first_square_capacity_increment import clique_search


def square(n):
    return isqrt(n) ** 2 == n


def closure(initial, limit):
    values = initial.copy()
    for k in range(len(values), limit + 1):
        span = max(values[i] + values[k - i] for i in range(1, k))
        values.append(span + square(span))
    return values


def supersolution(initial, limit):
    slope = max(Fraction(span + 2, k) for k, span in enumerate(initial) if k)
    values = initial.copy()
    for k in range(len(values), limit + 1):
        target = int(slope * k) - 1
        values.append(target - square(target))
    return slope, values


def next_prime(bound):
    number = bound + 1
    while any(number % d == 0 for d in range(2, isqrt(number) + 1)):
        number += 1
    return number


def main():
    _, _, extendable = clique_search(76)
    capacities = [0]
    for n in range(1, 77):
        previous = capacities[-1]
        capacities.append(previous + extendable((1 << n) - 1, previous + 1))
    assert capacities[12] == 5 and capacities[13] == 6
    inverse = [0] + [next(n for n, size in enumerate(capacities) if size >= k + 1) - 1
                     for k in range(1, capacities[-1])]
    assert inverse[5] == 12
    assert closure(inverse[:6], 20)[20] == 52

    cover = [0]
    for n in range(1, 53):
        cover.append(min(capacities[w] + cover[max(0, n - w)] for w in range(1, 14)))
    support = [i for i in range(52) if cover[i + 1] > cover[i]]
    assert len(support) == cover[52] == 21
    assert set(support) == {5 * j + offset for j in range(10) for offset in (0, 2)} | {50}
    assert all(sum(s <= x < s + w for x in support) <= capacities[w]
               for w in range(1, 14) for s in range(53 - w))
    print('Real rank arithmetic gives D(52) <= 20; ordinary small-window tests allow 21.')
    print('Ordinary-test 21-point support:', support)

    triples = 0
    local_prime_tests = 0
    limit = 90
    for cutoff in range(1, len(inverse)):
        initial = inverse[:cutoff + 1]
        generated = closure(initial, limit)
        slope, bound = supersolution(initial, limit)
        assert generated[:cutoff + 1] == bound[:cutoff + 1] == initial
        assert all(not square(x) and not square(y) and x <= y <= slope * k
                   for k, (x, y) in enumerate(zip(generated, bound)) if k)
        assert all(x <= y for x, y in zip(generated, inverse))
        for k in range(2, limit + 1):
            for i in range(1, k):
                assert generated[i] + generated[k - i] <= generated[k]
                assert bound[i] + bound[k - i] <= bound[k]
                triples += 1
        prime = next_prime(max(cutoff, -(-slope.numerator // slope.denominator)))
        for k in range(1, limit + 1):
            assert prime * k >= generated[k]
            if k <= cutoff:
                assert not square(prime * k)
                local_prime_tests += 1
    print(f'{triples} recursive and supersolution split checks; '
          f'{local_prime_tests} genuine local-rank square checks.')


if __name__ == '__main__':
    main()
