from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations
from math import isqrt, prod
from random import Random

from check_adaptive_square_entropy import extremizers


def quadratic_character(value, prime):
    residue = value % prime
    return 0 if residue == 0 else 1 if pow(residue, (prime - 1) // 2, prime) == 1 else -1


def check_character_expansion():
    generator = Random(20261127)
    primes = (3, 5, 7, 11)
    for prime in primes:
        character = [quadratic_character(x, prime) for x in range(prime)]
        for shift in range(prime):
            correlation = sum(character[x] * character[(x + shift) % prime] for x in range(prime))
            assert correlation == (prime - 1 if shift == 0 else -1)

    tests = 0
    for count in range(1, len(primes) + 1):
        for block in combinations(primes, count):
            for _ in range(5):
                left = generator.sample(range(1000), 13)
                right = generator.sample(range(1000, 2000), 17)
                direct = sum(
                    all(quadratic_character(y - x, p) == 1 for p in block)
                    for x in left
                    for y in right
                )
                expansion = len(left) * len(right)
                for size in range(1, count + 1):
                    for subset in combinations(block, size):
                        modulus = prod(subset)
                        x_counts = Counter(x % modulus for x in left)
                        y_counts = Counter(y % modulus for y in right)
                        expansion += sum(
                            x_count * y_count
                            * prod(
                                quadratic_character(y - x, p) - int((y - x) % p == 0)
                                for p in subset
                            )
                            for x, x_count in x_counts.items()
                            for y, y_count in y_counts.items()
                        )
                assert expansion == (1 << count) * direct
                tests += 1
    return tests


def check_hulls():
    graphs = induced_graphs = 0
    for width in (34, 56, 73):
        for points in extremizers(width):
            for root in range(2, isqrt(len(points) // 2) + 1):
                modulus = root**2
                by_residue = defaultdict(list)
                for x in points:
                    by_residue[x % modulus].append(x)
                hulls = [(min(xs), max(xs)) for xs in by_residue.values() if len(xs) >= 2]
                weights = [(y - x) // modulus for x, y in hulls]
                masks = [0] * len(hulls)
                squares = {r**2 % modulus for r in range(modulus)}
                for (i, (x, y)), (j, (xx, yy)) in combinations(enumerate(hulls), 2):
                    if ((xx - x) % modulus in squares and yy > x) or (
                        (x - xx) % modulus in squares and y > xx
                    ):
                        masks[i] |= 1 << j
                        masks[j] |= 1 << i
                best = [0] * (1 << len(hulls))
                for subset in range(1, len(best)):
                    first = subset & -subset
                    i = first.bit_length() - 1
                    remaining = subset ^ first
                    best[subset] = max(
                        best[remaining], weights[i] + best[remaining & ~masks[i]]
                    )
                    score = sum(
                        Fraction(weight, 1 + (mask & subset).bit_count())
                        for j, (weight, mask) in enumerate(zip(weights, masks))
                        if subset >> j & 1
                    )
                    assert best[subset] >= score
                    induced_graphs += 1
                graphs += 1
    return graphs, induced_graphs


if __name__ == "__main__":
    print("CRT expansions", check_character_expansion())
    print("hull graphs and induced subgraphs", *check_hulls())
