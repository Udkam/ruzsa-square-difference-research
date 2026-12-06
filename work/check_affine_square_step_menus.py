"""Check actual output matchings for fixed and shared affine menus."""

from itertools import combinations, product
from math import gcd, isqrt
from random import Random

from check_stable_thin_wing_square_cuts import exact_intervals


def is_square(value):
    return value >= 0 and isqrt(value) ** 2 == value


def legal(values):
    return all(not is_square(abs(x - y)) for x, y in combinations(sorted(values), 2))


def next_in_class_above_sqrt(value, residue, modulus):
    return residue + ((isqrt(value) - residue) // modulus + 1) * modulus


def merge_residues(a, m, b, n):
    assert gcd(m, n) == 1
    return a + m * ((b - a) * pow(m, -1, n) % n), m * n


def guard(old, template, modulus, width):
    signed_squares = {sign * n * n % modulus for n in range(modulus) for sign in (-1, 1)}
    forbidden = {(z + r) % modulus for z in template for r in signed_squares}
    shifts = range(modulus)
    removed = [
        {x for x in old if (x - shift) % modulus in forbidden} for shift in shifts
    ]
    best = min(shifts, key=lambda shift: len(removed[shift]))
    assert len(removed[best]) * modulus <= len(old) * len(forbidden)
    planted = {x + best for x in template}
    keep = old - removed[best]
    assert not keep & planted
    result = keep | planted
    assert min(result) >= 0 and max(result) < width and legal(result)
    return result, best


def check_outputs(low, high, q, low_pairs, high_pairs):
    output = {a + q * q * b for a, b in product(low, high)}
    assert len(output) == len(low) * len(high)
    used = set()
    for (a, a_next), (b, b_next) in product(low_pairs, high_pairs):
        first = a + q * q * b
        last = a_next + q * q * b_next
        assert first in output and last in output and last > first
        assert is_square(last - first) and first not in used and last not in used
        used.update((first, last))
    return len(used) // 2


def check_odd_menu(hosts):
    modulus = 3 * 5 * 7 * 11
    stride = 4 * modulus * modulus
    width, high_width = 32 * stride, 40 * stride
    q0 = isqrt(width) + 1
    q0 += (q0 + 1) % 2
    menu = [q0 + 2 * i for i in range(5)]
    residuals = [
        next_in_class_above_sqrt(2 * q * q, 0, 2) ** 2 - 2 * q * q for q in menu
    ]
    assert all(0 < d < width // 4 and d % 4 == 2 for d in residuals)
    signed_squares = {sign * n * n % modulus for n in range(modulus) for sign in (-1, 1)}
    random = Random(205)
    for _ in range(10000):
        offsets = [4 * random.randrange(modulus) for _ in menu]
        if all(
            (offsets[i] - offsets[j]) % modulus not in signed_squares
            and (offsets[i] + residuals[i] - offsets[j] - residuals[j]) % modulus
            not in signed_squares
            for i, j in combinations(range(len(menu)), 2)
        ):
            break
    else:
        raise AssertionError("no compatible offsets for the fixture")

    planted_low = {
        stride * a + x + t
        for a, (x, d) in product(hosts[16], zip(offsets, residuals))
        for t in (0, d)
    }
    planted_high = {stride * b + t for b in hosts[20] for t in (0, 2)}
    assert legal(planted_low) and legal(planted_high)
    low, tl = guard({4 * a + 1 for a in hosts[16]}, planted_low, modulus, width)
    high, th = guard({4 * b + 1 for b in hosts[20]}, planted_high, modulus, high_width)
    matchings = [
        check_outputs(
            low, high, q,
            [(stride * a + x + tl, stride * a + x + tl + d) for a in hosts[16]],
            [(stride * b + th, stride * b + th + 2) for b in hosts[20]],
        )
        for q, x, d in zip(menu, offsets, residuals)
    ]
    print(f"Odd menu of {len(menu)} maps: disjoint square edges per image {matchings}")

    # The single-map example has an actual matching on one quarter of its output.
    q, d = menu[0], residuals[0]
    small_low = {4 * a + t for a in hosts[16] for t in (0, d)}
    small_high = {4 * b + t for b in hosts[20] for t in (0, 2)}
    assert legal(small_low) and legal(small_high)
    matches = check_outputs(
        small_low, small_high, q,
        [(4 * a, 4 * a + d) for a in hosts[16]],
        [(4 * b, 4 * b + 2) for b in hosts[20]],
    )
    assert 4 * matches == len(small_low) * len(small_high)
    print(f"Fixed map: {matches} disjoint edges in {4 * matches} actual outputs")


def root_mod_prime_square(value, prime):
    root = next(z for z in range(prime) if z * z % prime == value % prime)
    return next(root + prime * j for j in range(prime)
                if (root + prime * j) ** 2 % (prime * prime) == value % (prime * prime))


def check_polynomial_menu(hosts):
    radix = 205 ** 2
    residues = (0, 2, 8, 14, 77, 79, 85, 96, 103, 109, 111, 181)
    digits = [lo + 205 * hi for hi in (0, 1, 27, 204) for lo in residues]
    square_residues = {i * i % radix for i in range(radix)}
    assert all((x - y) % radix not in square_residues
               for x, y in product(digits, repeat=2) if x != y)
    gap = radix + 1
    split_primes = [
        p for p in range(3, 100, 2)
        if gap % p and radix % p and
        all(p % d for d in range(2, isqrt(p) + 1)) and
        any(z * z % p == gap % p for z in range(p))
    ][:2]
    assert len(split_primes) == 2
    modulus = split_primes[0] * split_primes[1]
    h_root, h_mod = merge_residues(
        root_mod_prime_square(gap, 5), 25, root_mod_prime_square(gap, 41), 1681
    )
    assert h_mod == radix
    for p in split_primes:
        root = next(z for z in range(p) if z * z % p == gap % p)
        h_root, h_mod = merge_residues(h_root, h_mod, root, p)
    assert h_mod == radix * modulus and h_root * h_root % h_mod == gap % h_mod
    guards = (5, 13, 17, 29, 37, 53, 61, 73, 89)
    width = (1000 * gap * h_mod * max(guards)) ** 2
    high_width = 3 * width
    first = isqrt(width)
    labels = digits[:16]
    menu = [
        ((first + 50 * i + parity - 1) // parity) * parity
        for i, parity in enumerate((1, 2, 3, 4) * 4)
    ]
    assert any(q % 2 for q in menu) and any(q % 2 == 0 for q in menu)
    placed = []
    for q, word in zip(menu, labels):
        guard_prime = next(p for p in guards if (q * gap * h_mod) % p)
        squares = {i * i % guard_prime for i in range(guard_prime)}
        z0 = next(z for z in range(guard_prime)
                  if (z * z - gap * q * q) % guard_prime not in squares)
        root, step = merge_residues(q * h_root % h_mod, h_mod, z0, guard_prime)
        root = next_in_class_above_sqrt(gap * q * q, root, step)
        delta = root * root - gap * q * q
        stride = 4 * radix * modulus ** 2 * guard_prime ** 2
        offset, _ = merge_residues(word, radix, 0, modulus)
        assert is_square(stride) and delta % h_mod == 0
        assert 0 < delta < width // 2 and (delta % guard_prime not in squares)
        assert -delta % guard_prime not in squares
        placed.append((q, delta, offset, stride))
    high_stride = 4 * modulus * modulus
    planted_low = {stride * a + offset + t
                   for _, delta, offset, stride in placed
                   for a in hosts[16] for t in (0, delta)}
    planted_high = {high_stride * b + t for b in hosts[20] for t in (0, gap)}
    assert len(planted_low) == 2 * len(menu) * len(hosts[16])
    assert legal(planted_low) and legal(planted_high)
    low, tl = guard({4 * a + 1 for a in hosts[16]}, planted_low, modulus, width)
    high, th = guard({4 * b + 1 for b in hosts[20]}, planted_high, modulus, high_width)
    counts = [
        check_outputs(
            low, high, q,
            [(stride * a + offset + tl, stride * a + offset + tl + delta) for a in hosts[16]],
            [(high_stride * b + th, high_stride * b + th + gap) for b in hosts[20]],
        )
        for q, delta, offset, stride in placed
    ]
    print(f"Mixed-parity modulus-205 menu of {len(menu)} maps: matches per image {counts}")


if __name__ == "__main__":
    _, local_hosts = exact_intervals(20)
    check_odd_menu(local_hosts)
    check_polynomial_menu(local_hosts)
