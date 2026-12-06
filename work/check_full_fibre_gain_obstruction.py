"""Check the full-fibre phase formula and the exact 25-to-36 obstruction."""

from functools import cache
from itertools import combinations
from math import isqrt

from check_wide_exchange_paths import conflict, maximum_independent


@cache
def capacity(length):
    return maximum_independent(range(length))


def phase_capacity(n, modulus, phase):
    t, remainder = divmod(n, modulus**2)
    s, u = divmod(remainder, modulus)
    return modulus * capacity(t) + (capacity(t + 1) - capacity(t)) * (s + (phase < u))


def vulnerable_count(old, modulus, phase):
    residues = {r**2 % modulus for r in range(modulus)}
    return sum((a - phase) % modulus in residues for a in old)


def extrema(old, modulus):
    gains = []
    increments = []
    for phase in range(modulus):
        final = phase_capacity(36, modulus, phase)
        gains.append(final - vulnerable_count(old, modulus, phase))
        increments.append(final - phase_capacity(25, modulus, phase))
    return max(gains), max(increments)


old_witness = (2, 4, 7, 9, 12, 14, 17, 19, 22, 24)
long_witness = (1, 13, 15, 18, 20, 23, 25, 28, 30, 33, 35)
assert 11**4 <= 25**3 < 12**4
assert all(not conflict(a, b) for witness in (old_witness, long_witness)
           for a, b in combinations(witness, 2))
assert capacity(25) == len(old_witness) == 10
assert capacity(36) == len(long_witness) == 11

old_optima = list(maximum_independent(range(25), all_optima=True))
assert len(old_optima) == 5 and old_witness in old_optima
dominating_optima = [old for old in old_optima
                     if all(any(conflict(a, y) for a in old) for y in range(36))]
assert len(dominating_optima) == 3 and old_witness in dominating_optima


def is_prime(n):
    return n >= 2 and all(n % k for k in range(2, isqrt(n) + 1))


def is_admissible(n):
    primes = [p for p in range(2, n + 1) if is_prime(p) and n % p == 0]
    return bool(primes) and all(p % 4 == 1 and n % (p**2) != 0 for p in primes)


small_moduli = [m for m in range(2, 36) if is_admissible(m)]
expected = {5: (0, 0), 13: (-1, 1), 17: (-1, 1), 29: (-2, 1)}
assert small_moduli == list(expected)
for p, result in expected.items():
    assert extrema(old_witness, p) == result
    assert all(extrema(old, p)[0] <= 0 for old in old_optima)

phase_checks = 0
for p in [*small_moduli, 65]:
    for n in range(46):
        for phase in range(p):
            direct = maximum_independent(range(phase, n, p))
            assert phase_capacity(n, p, phase) == direct
            phase_checks += 1
    for n in range(46):
        for w in range(n, 46):
            increments = [phase_capacity(w, p, c) - phase_capacity(n, p, c)
                          for c in range(p)]
            assert max(increments) - min(increments) <= 1

print(f"D(25)=10; D(36)=11; old optima={len(old_optima)}; "
      f"dominating optima={len(dominating_optima)}")
print(f"All {phase_checks} direct phase capacities verified. "
      f"(raw optimum, maximum phase increment) for witness: {expected}")
