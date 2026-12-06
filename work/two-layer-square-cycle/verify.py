"""Verify the 16-point integer cycle, using only the Python standard library."""

from itertools import combinations
from math import isqrt
from random import Random


def local_choice(m, p, square_roots, rng):
    multiplier = 2 if m % p in square_roots else 16
    d = multiplier * m % p
    s_plus = square_roots[(m + d) % p]
    s_minus = square_roots[(m - d) % p]
    half = pow(2, -1, p)
    q0 = (s_plus + s_minus) * half % p
    w0 = (s_plus - s_minus) * half % p
    assert d not in square_roots and -d % p not in square_roots
    lam = (q0 + w0) * pow(2 * w0, -1, p) % p
    for _ in range(1000):
        z = [rng.randrange(p) for _ in range(4)]
        pairs = list(zip(z, z[1:] + z[:1]))
        c = [(b - a) * half % p for a, b in pairs]
        even = [v % p for a, step in zip(z, c) for v in (a, a + step)]
        odd = [v % p for a, step in zip(z, c)
               for v in (a + lam * step, a + (1 + lam) * step)]
        if len(set(even)) == len(set(odd)) == 8:
            return q0, w0, c
    raise AssertionError("could not find collision-free interpolation parameters")


def four_squares(n):
    """Search near the top two roots in the fixed test inputs."""
    if n == 0:
        return (0, 0, 0, 0)
    if not n % 4:
        return tuple(2*x for x in four_squares(n // 4))
    a_max = isqrt(n)
    for a in range(a_max, max(-1, a_max - 256), -1):
        after_a = n - a*a
        odd_scale = after_a
        while odd_scale and not odd_scale % 4:
            odd_scale //= 4
        if odd_scale % 8 == 7:
            continue
        b_max = isqrt(after_a)
        for b in range(b_max, max(-1, b_max - 256), -1):
            after_b = after_a - b*b
            if after_b % 4 == 3:
                continue
            for c in range(isqrt(after_b), -1, -1):
                d = isqrt(after_b - c*c)
                if c*c + d*d == after_b:
                    return a, b, c, d
    raise AssertionError(n)


def check_host(m, p, square_roots, rng):
    q0, w0, c = local_choice(m, p, square_roots, rng)
    q = isqrt(m) - 1
    q -= (q - q0) % p
    t = m - q*q
    base_step = 2 * (w0*w0 - t) // p
    assert 2 * (w0*w0 - t) == p * base_step
    w = [w0 + p * ((step - base_step) * pow(4*w0, -1, p) % p)
         for step in c]
    for level in (2, 3):
        remainder = 4*t - sum(x*x for x in w)
        assert remainder % p**level == 0
        correction = (remainder // p**level) * pow(2*w[-1], -1, p) % p
        w[-1] += correction * p**level
    remainder = 4*t - sum(x*x for x in w)
    assert remainder >= 0 and remainder % p**4 == 0
    v = four_squares(remainder // p**4)
    b_values = [b for wi, vi in zip(w, v) for b in (wi + p*p*vi, wi - p*p*vi)]
    roots = [r for b in b_values for r in (q+b, q-b)]
    positions = [0]
    for root in roots:
        assert root > 0
        positions.append(positions[-1] + root*root - m)
    assert positions.pop() == 0
    assert len(set(positions)) == 16
    for i, j in combinations(range(16), 2):
        delta = positions[j] - positions[i]
        for signed in (delta, -delta):
            if signed % p:
                assert signed % p not in square_roots
            else:
                assert signed % (p*p)
        assert isqrt(abs(delta))**2 != abs(delta)
    for j, root in enumerate(roots):
        assert m + positions[(j+1) % 16] - positions[j] == root*root
    return max(positions) - min(positions)


def main():
    total_classes = 0
    total_hosts = 0
    for p in (277, 397):
        square_roots = {x*x % p: x for x in range(p)}
        rng = Random(p)
        for residue in range(1, p):
            local_choice(residue, p, square_roots, rng)
            total_classes += 1
        for k in (1, 2, 3, 4, 7, 8, 13, 16):
            m = 10**46 + k
            assert m % p
            span = check_host(m, p, square_roots, rng)
            assert span * 10**6 < m
            total_hosts += 1
    print(f"{total_classes} nonzero residue classes; {total_hosts} integer cycles verified")


if __name__ == "__main__":
    main()
