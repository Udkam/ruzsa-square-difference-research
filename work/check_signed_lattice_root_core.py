"""Exact finite example of signed CRT roots and square neighbours in a lattice rectangle."""

from functools import cache
from itertools import combinations, product
from math import isqrt, lcm, prod


K = 8
B = (0, 2, 5, 7)
PRIMES = (13441, 20161, 26881, 33601, 47041, 100801, 127681, 134401)
P = 1008001
J = prod(PRIMES)
L = J * P


def crt(values, moduli):
    modulus = prod(moduli)
    return sum(v * (modulus // p) * pow(modulus // p, -1, p)
               for v, p in zip(values, moduli)) % modulus


def certified_proth_prime():
    # For n=k*2^m+1 with 0<k<2^m odd, this modular witness proves primality.
    radix = 1 << ((L.bit_length() + 1) // 2)
    k = (4 * L // (5 * radix)) | 1
    while k < radix:
        candidate = k * radix + 1
        for witness in (3, 5, 7, 11, 13):
            if pow(witness, (candidate - 1) // 2, candidate) == candidate - 1:
                return candidate, witness
        k += 2
    raise AssertionError('No Proth witness before the radix limit')


@cache
def root_mod(value, p):
    return next(x for x in range(1, (p + 1) // 2) if x * x % p == value)


def signed_roots(value):
    roots = [root_mod(value % p, p) for p in PRIMES]
    return [crt([s * r for s, r in zip(signs, roots)], PRIMES)
            for signs in product((-1, 1), repeat=len(roots))]


def first_root(value, lower, upper):
    # Keep just one square root modulo P. Check integer lifts of the J roots.
    rp = root_mod(value % P, P)
    for rj in signed_roots(value):
        residue = crt((rj, rp), (J, P))
        root = residue + ((lower - residue + L - 1) // L) * L
        if root <= upper:
            return root
    raise AssertionError('No root in the prescribed interval')


def ceilroot(value):
    return isqrt(value - 1) + 1


def verify_color_moments(q, high_gaps):
    # This is a separate local check for the common translation of three colors.
    p0 = 141121
    assert (p0 - 1) % (8 * lcm(*range(1, K + 1))) == 0
    assert all(p0 % divisor for divisor in range(2, isqrt(p0) + 1))
    squares = {x * x % p0 for x in range(1, (p0 + 1) // 2)}
    colors = [0]
    while len(colors) < 3:
        colors.append(next(x for x in range(colors[-1] + 1, p0)
                           if all((x - old) % p0 not in squares for old in colors)))
    shifts = [(v + h * q * q) % p0 for v in colors for h in high_gaps]
    assert len(set(shifts)) == len(shifts)
    counts = [sum((s + v) % p0 in squares for s in shifts) for v in range(p0)]
    first = len(shifts) * (p0 - 1) // 2
    pairs = sum((p0 - 3 - 2 * (1 if (x - y) % p0 in squares else -1)) // 4
                for x, y in combinations(shifts, 2))
    assert sum(counts) == first and sum(n * n for n in counts) == first + 2 * pairs
    print('color modulus, separated colors, distinct shifts, exact second moment numerator:',
          p0, colors, len(shifts), first + 2 * pairs)


def verify():
    moduli = (*PRIMES, P)
    for p in moduli:
        assert (p - 1) % (8 * lcm(*range(1, K + 1))) == 0
        assert all(p % divisor for divisor in range(2, isqrt(p) + 1))
    assert all(isqrt(y - x) ** 2 != y - x for x, y in combinations(B, 2))
    q, witness = certified_proth_prime()
    N = q * q
    assert q < L < 2 * q and q > 2 * isqrt(K) + 2
    high_gaps = sorted({y - x for x, y in combinations(B, 2)})

    p = PRIMES[0]
    local = {x * x % p for x in range(1, (p + 1) // 2)}
    for h, k in combinations(high_gaps, 2):
        shift = (k - h) * N % p
        assert sum((x + shift) % p in local for x in local) == (p - 5) // 4

    contacts = {}
    gap_ppm = {}
    for h in high_gaps:
        value = h * N
        residues = sorted(x * pow(P, -1, J) % J for x in signed_roots(value))
        gaps = [y - x for x, y in zip(residues, residues[1:] + [residues[0] + J])]
        gap_ppm[h] = (10**6 * max(gaps) + J - 1) // J
        below = first_root(value, ceilroot(value - N // 3), isqrt(value - 1))
        above = first_root(value, ceilroot(value + 1), isqrt(value + N // 3))
        displacements = (below * below - value, above * above - value)
        assert -N // 3 <= displacements[0] < 0 < displacements[1] <= N // 3
        assert all(delta % L == 0 for delta in displacements)
        contacts[h] = displacements

    # Select an exterior label guaranteed to survive the modular deletion.
    # Force three distinct upward shifts to be unit squares in every modulus.
    rising = B[1:]
    offsets = []
    for p in moduli:
        m = next(m for m in range(1, p) if pow(m, (p - 1) // 2, p) == p - 1
                 and all(pow((m + h) % p, (p - 1) // 2, p) == 1 for h in rising))
        offsets.append(m)
    a = N // 2
    r = (a + N * crt(offsets, moduli)) % L
    assert all(pow((a - r) % p, (p - 1) // 2, p) == p - 1 for p in PRIMES)
    partners = []
    for h in rising:
        root = first_root(h * N + r - a, ceilroot(h * N - a), isqrt(h * N + N - 1 - a))
        e = a + root * root - h * N
        assert 0 <= e < N and e % L == r and 0 < root < N // 2
        partners.append(e)
    assert len(set(partners)) == len(rising)

    # Exercise both boundary anchors and one central anchor on all four high labels.
    anchors = (r, r + ((a - r) // L) * L, r + ((N - 1 - r) // L) * L)
    min_link = len(B)
    for e in anchors:
        inward = 1 if e <= (N - 1) // 2 else -1
        for b in B:
            side = max(([x for x in B if x < b], [x for x in B if x > b]), key=len)
            lows = []
            for other in side:
                direction = 1 if other > b else -1
                h = abs(other - b)
                delta = contacts[h][int(direction * inward > 0)]
                endpoint = e + direction * delta
                difference = abs((endpoint + N * other) - (e + N * b))
                assert 0 <= endpoint < N and endpoint % L == r
                assert 0 < difference == isqrt(difference) ** 2
                lows.append(endpoint)
            assert len(set(lows)) == len(side)
            min_link = min(min_link, len(side))
    print('q, Proth witness:', q, witness)
    print('J, P, distinct signed roots:', J, P, 2 ** len(PRIMES))
    print('unit-square pair count modulo first prime:', (PRIMES[0] - 5) // 4)
    print('upper-rounded maximum circular gap in ppm by high gap:', gap_ppm)
    print('internal displacements with both signs:', len(contacts))
    print('minimum distinct links for three anchors and all high labels:', min_link)
    print('distinct external low and high partners:', len(partners))
    verify_color_moments(q, high_gaps)


if __name__ == '__main__':
    verify()
