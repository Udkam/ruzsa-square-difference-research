"""Check fixed root menus directly against every exterior subset on sparse inputs."""
from itertools import combinations
from functools import lru_cache
from math import isqrt
from random import Random


def square(n):
    return n > 0 and isqrt(n) ** 2 == n


def independent(values):
    return all(not square(abs(a - b)) for a, b in combinations(values, 2))


def add_point(points, x):
    if x not in points and all(not square(abs(x - a)) for a in points):
        points.append(x)


def allocate(A, b, L, T, roots):
    ends = list(range(T, L - T + 1, T)) + [L]
    assignment = {}
    left = 0
    forbidden = {0} | {sign * r * r for r in roots for sign in (-1, 1)}
    for right in ends:
        for x in sorted(a for a in A if left <= a < right and (b - a) % 4 < 2):
            choices = set(range(left, right))
            for p in [*A, *assignment.values()]:
                choices.difference_update(p + d for d in forbidden)
            assignment[x] = min(z for z in choices if (b - z) % 4 >= 2)
            assert abs(assignment[x] - x) < 2 * T
        left = right
    return assignment


def verify():
    rng = Random(427803)
    layouts = moved = root_menus = tight_inputs = 0
    for trial in range(120):
        T = rng.randrange(240, 450)
        L = rng.randrange(2 * T, 7 * T)
        b = rng.randrange(4)
        E = []
        while len(E) < 4:
            add_point(E, 4 * rng.randrange((L + 3) // 4, (L + 210) // 4) + b)
        A = []
        for y in E:
            roots = [r for r in range(1, isqrt(y) + 1) if 0 <= y - r * r < L]
            rng.shuffle(roots)
            for r in roots:
                before = len(A)
                add_point(A, y - r * r)
                if len(A) > before:
                    break
        while len(A) < 8:
            add_point(A, rng.randrange(L))
        assert independent(A) and independent(E)
        local_load = max(sum(z <= a < z + 6 * T for a in A) for z in A)
        for roots in [{1, 2, 3}, {3, 8, 21}, {rng.randrange(1, 75) for _ in range(3)}]:
            assert 2 * (2 * len(roots) + 1) * local_load < T / 2 - 1
            assignment = allocate(A, b, L, T, roots)
            root_menus += 1
            if T / 2 - 1 - 2 * (2 * len(roots) + 1) * local_load < 30:
                tight_inputs += 1
            for n in range(len(E) + 1):
                for B in combinations(E, n):
                    blocked = {x for x in A if any(square(y - x) for y in B)}
                    points = [assignment[x] if x in blocked else x for x in A]
                    assert len(set(points)) == len(A)
                    assert all(0 <= x < L for x in points)
                    assert all(not square(y - x) for x in points for y in B)
                    assert all(abs(x - z) not in {r * r for r in roots}
                               for x, z in combinations(points, 2))
                    moved += len(blocked)
                    layouts += 1
    print(root_menus, "root menus;", layouts, "layouts;", moved,
          "actual moves;", tight_inputs, "menus with under 30 units of guaranteed slack")


def verify_complete_fibres():
    from check_wide_exchange_paths import maximum_independent

    @lru_cache(None)
    def capacity(n):
        return maximum_independent(range(n))

    @lru_cache(None)
    def fibre_capacity(n, modulus, c):
        p2 = modulus ** 2
        total = sum(capacity(len(range(r, n, p2))) for r in range(c, p2, modulus))
        assert total == maximum_independent(range(c, n, modulus))
        return total

    count = 0
    for primes in [(5,), (13,), (5, 13)]:
        modulus = 1
        for p in primes:
            modulus *= p
        residues = {p: {r * r % p for r in range(p)} for p in primes}
        for L in range(3, 24):
            for A in maximum_independent(range(L), True):
                for c in range(modulus):
                    bad = [x for x in A if all((x - c) % p in residues[p] for p in primes)]
                    deficit = len(bad) - fibre_capacity(L, modulus, c)
                    assert deficit >= 0
                    for H in (1, 4, 7):
                        inc = fibre_capacity(L + H, modulus, c) - fibre_capacity(L, modulus, c)
                        assert capacity(L + H) - len(A) >= inc - deficit
                        count += 1
    print(count, "exact interval, phase and extension checks")


if __name__ == "__main__":
    verify()
    verify_complete_fibres()
