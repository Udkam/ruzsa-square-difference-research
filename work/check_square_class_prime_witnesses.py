"""Finite cross-check of square-class critical exponents and prime witnesses."""

from itertools import combinations
from math import isqrt


def is_prime(n):
    return n >= 2 and all(n % a for a in range(2, isqrt(n) + 1))


def square_class(n, primes):
    bits = 0
    for i, p in enumerate(primes):
        while n % p == 0:
            bits ^= 1 << i
            n //= p
        if n == 1:
            break
    return bits


def binary_rank(vectors):
    basis = {}
    for v in vectors:
        while v:
            i = v.bit_length() - 1
            if i not in basis:
                basis[i] = v
                break
            v ^= basis[i]
    return len(basis)


def critical_exponent(vectors):
    rank = binary_rank(vectors)
    coefficients = [0] * (rank + 1)
    for count in range(len(vectors) + 1):
        sign = (-1) ** count
        for subset in combinations(vectors, count):
            coefficients[rank - binary_rank(subset)] += sign
    for k in range(rank + 1):
        if sum(c * 2 ** (k * i) for i, c in enumerate(coefficients)) > 0:
            return k
    raise AssertionError("Expected nonzero input classes")


def witness_masks(differences, primes):
    for p in primes:
        mask = 0
        for i, t in enumerate(differences):
            if pow(t, (p - 1) // 2, p) == p - 1:
                mask |= 1 << i
        if mask:
            yield p, mask


def fewest_prime_tests(differences, primes):
    masks = {mask for _, mask in witness_masks(differences, primes)}
    full = (1 << len(differences)) - 1
    reachable = {0}
    for k in range(len(differences) + 1):
        if full in reachable:
            return k
        reachable |= {current | mask for current in reachable for mask in masks}
    raise AssertionError("Finite prime search missed some input")


def check():
    prime_basis = [p for p in range(2, 21) if is_prime(p)]
    tests = [p for p in range(5, 5000) if p % 4 == 1 and is_prime(p)]
    inputs = [d for d in range(2, 17) if isqrt(d) ** 2 != d]
    classes = {d: square_class(d, prime_basis) for d in inputs}
    checked = 0
    for length in range(6):
        for differences in combinations(inputs, length):
            vectors = [classes[d] for d in differences]
            assert critical_exponent(vectors) == fewest_prime_tests(differences, tests)
            checked += 1

    layouts = 0
    for length in range(1, 5):
        for rest in combinations(range(1, 19), length - 1):
            points = (0, *rest)
            gaps = sorted({b - a for a, b in combinations(points, 2)})
            if any(isqrt(d) ** 2 == d for d in gaps):
                continue
            full = (1 << len(gaps)) - 1
            best_product = {0: 1}
            for p, mask in witness_masks(gaps, tests):
                for covered, old_product in list(best_product.items()):
                    merged = covered | mask
                    value = old_product * p
                    if merged not in best_product or value < best_product[merged]:
                        best_product[merged] = value
            assert best_product[full] >= len(points) ** 2
            layouts += 1

    example = [2, 3, 5, 6, 8]
    masks = dict(witness_masks(example, [5, 17]))
    assert (masks[5] | masks[17]) == (1 << len(example)) - 1
    assert critical_exponent([classes[d] for d in example]) == 2
    late = [5, 6, 11, 13]
    assert next(p for p, mask in witness_masks(late, tests) if mask == 15) == 593
    print(f"{checked} gap lists, {layouts} square-difference-free layouts, explicit witnesses 5 and 17")


if __name__ == "__main__":
    check()
