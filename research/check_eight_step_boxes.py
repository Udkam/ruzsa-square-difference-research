"""Verify the six cyclic axes of the finite example using integer arithmetic."""

from itertools import combinations, count, product
from math import isqrt, prod


PRIME = 17
HIGH = (0, 2, 15)
H = (2, 13, 15)
ROOTS = tuple(k * 2**130 + 1 for k in (10057, 10059))
RESIDUES = (1, 5, 25, -31)


def modular_root(value, exponent):
    root = next(r for r in range(PRIME) if (r*r-value) % PRIME == 0)
    modulus = PRIME
    inverse = pow(2*root, -1, PRIME)
    for _ in range(1, exponent):
        digit = ((value-root*root) // modulus) * inverse % PRIME
        root += digit * modulus
        modulus *= PRIME
    assert (value-root*root) % modulus == 0
    return root


def four_squares(value):
    # The explicit example needs only the first few candidates in each loop.
    for a in range(isqrt(value), -1, -1):
        tail = value-a*a
        odd_part = tail
        while odd_part and odd_part % 4 == 0:
            odd_part //= 4
        if odd_part % 8 == 7:
            continue
        for b in range(isqrt(tail), -1, -1):
            pair = tail-b*b
            if pair % 4 == 3:
                continue
            for c in range(isqrt(pair), isqrt(pair//2)-1, -1):
                d = isqrt(pair-c*c)
                if c*c+d*d == pair:
                    return a, b, c, d
    raise AssertionError("no four-square representation")


def axis(q, h, v):
    mod = PRIME**(v+1)
    limit = isqrt(h*q*q)
    centers = []
    for delta in RESIDUES:
        residue = modular_root(h*q*q + PRIME**v*delta, 2*v+2)
        centers.append(limit - (limit-residue) % (mod*mod))
    remainder = 4*h*q*q - sum(r*r for r in centers)
    assert remainder >= 0 and remainder % (mod*mod) == 0
    corrections = four_squares(remainder // (mod*mod))
    roots = [r + sign*mod*a for r, a in zip(centers, corrections)
             for sign in (1, -1)]
    assert all(r > 0 for r in roots)
    positions = [0]
    for r in roots:
        positions.append(positions[-1] + r*r - h*q*q)
    assert positions.pop() == 0
    assert len({(x//(PRIME**v)) % PRIME for x in positions}) == 8
    for x, y in combinations(positions, 2):
        assert (x-y) % (PRIME**v) == 0 and (x-y) % mod != 0
    for i in range(8):
        distance = h*q*q + positions[(i+1) % 8] - positions[i]
        assert distance == roots[i]**2
    return positions


def main():
    for k, q, witness in zip((10057, 10059), ROOTS, (3, 5)):
        # Proth's criterion. The odd multiplier is smaller than 2**130.
        assert k < 2**130 and pow(witness, (q-1)//2, q) == q-1
    assert ROOTS[-1]**2 <= 2*ROOTS[0]**2
    assert sorted({y-x for x, y in combinations(HIGH, 2)}) == list(H)
    assert all(isqrt(h)**2 != h for h in H)
    axes = {(q, h): axis(q, h, v) for (q, h), v in
            zip(product(ROOTS, H), count(1, 2))}
    low = {sum(xs) for xs in product(*axes.values())}
    assert len(low) == prod(len(xs) for xs in axes.values()) == 8**6

    # Each axis pair has a different odd valuation. This verifies square
    # avoidance of every two different addresses, including different anchors.
    anchor_difference = 2*PRIME**12
    assert isqrt(anchor_difference)**2 != anchor_difference
    with_anchors = low | {x+anchor_difference for x in low}
    assert len(with_anchors) == 2*len(low)
    diameter = max(with_anchors) - min(with_anchors)
    ambient = ROOTS[0]**2
    assert diameter < ambient
    edge_checks = 0
    for q, b in product(ROOTS, HIGH):
        for bp in HIGH:
            if bp == b:
                continue
            positions = axes[q, abs(bp-b)]
            step = 1 if bp > b else -1
            for i, x in enumerate(positions):
                change = positions[(i+step) % 8]-x
                distance = abs(q*q*(bp-b)+change)
                assert isqrt(distance)**2 == distance
                edge_checks += 1
    print(f"roots = {ROOTS}, phase edge checks = {edge_checks}")
    print(f"addresses = {len(low)}, anchored low points = {len(with_anchors)}")
    print(f"ambient / occupied diameter > {ambient//diameter - 1}")


if __name__ == "__main__":
    main()
