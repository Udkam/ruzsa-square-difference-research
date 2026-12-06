"""Enumerate all square-unit scalings and translations of the modulus-25 mask."""

from itertools import product
from math import gcd, isqrt

from check_prime_product_graph import direct_edges, primes_three_mod_four


MODULUS = 25
ROOT_DIVISOR = 5
MASK = {a for a in range(MODULUS) if a % 5 in (0, 2)}
SQUARE_UNITS = sorted({a * a % MODULUS for a in range(MODULUS) if gcd(a, MODULUS) == 1})
IMAGES = [{(u * a + t) % MODULUS for a in MASK}
          for u, t in product(SQUARE_UNITS, range(MODULUS))]


def check_orbits():
    squares = {a * a % MODULUS for a in range(MODULUS)}
    assert all((x - y) % MODULUS not in squares for x in MASK for y in MASK if x != y)
    for d in range(MODULUS):
        orbit = {u * d % MODULUS for u in SQUARE_UNITS}
        hits = sum(0 in image and d in image for image in IMAGES)
        pairs = sum((b - a) % MODULUS in orbit for a in MASK for b in MASK)
        assert hits * MODULUS * len(orbit) == len(IMAGES) * pairs


def check_table(n):
    rows = primes_three_mod_four(10 * n, 11 * n)
    cols = primes_three_mod_four(13 * n, 14 * n)
    residues = [p * q % MODULUS for p, q in product(rows, cols)]
    roots = []
    for (p, q), (r, s) in direct_edges(rows, cols):
        d = abs(p * q - r * s)
        h = isqrt(d)
        assert h * h == d and h
        roots.append((p * q % MODULUS, r * s % MODULUS, h))
    divisible = sum(h % ROOT_DIVISOR == 0 for _, _, h in roots)
    survivors = conflicts = 0
    for image in IMAGES:
        survivors += sum(a in image for a in residues)
        for a, b, h in roots:
            if a in image and b in image:
                assert a == b and h % ROOT_DIVISOR == 0
                conflicts += 1
    assert MODULUS * survivors == len(IMAGES) * len(MASK) * len(residues)
    assert MODULUS * conflicts == len(IMAGES) * len(MASK) * divisible
    print(f"n={n}: {len(residues)} cells, {len(roots)} conflicts, "
          f"{divisible} with root divisible by 5")
    return divisible, len(roots) - divisible


if __name__ == "__main__":
    check_orbits()
    counts = [check_table(n) for n in (46, 96, 128, 256)]
    assert all(sum(column) > 0 for column in zip(*counts))
    print(f"All {len(IMAGES)} affine masks passed the orbit and counting identities.")
