"""Exact physical-window budgets and CRT steps in fixed smooth cells."""

from collections import Counter, defaultdict
from itertools import combinations, product
from math import gcd, isqrt, prod

from check_mixed_modular_occupancy import squarefree_part
from check_ordered_square_conflicts import check_common_factor_step, check_ordered
from check_stable_thin_wing_square_cuts import exact_intervals


def check_window_caps(points, width, smooth, rough, capacities):
    sf = squarefree_part(smooth)
    step = smooth * rough
    square_step = step * sf * rough
    counts_checked = 0
    span = 1
    while span < width:
        blocks = Counter((x // span, x % rough) for x in points)
        quotient_width = (span + square_step - 1) // square_step
        cap = min((span + step - 1) // step, sf * rough * capacities[quotient_width])
        assert all(count <= cap for count in blocks.values())
        if 2 * span <= smooth:
            assert max(Counter(x // (2 * span) for x in points).values()) == 1
        counts_checked += len(blocks)
        span *= 2
    return counts_checked


def same_smooth_cell(seed, smooth, shift):
    sf = squarefree_part(smooth)
    points = {
        shift + smooth * (u + sf * a) for u in range(sf) for a in seed
    }
    assert len(points) == sf * len(seed)
    assert all(x % smooth == shift for x in points)
    assert all(isqrt(y - x) ** 2 != y - x for x, y in combinations(sorted(points), 2))
    return points


def check_crt_rows(points, smooth, rough_moduli):
    rows = defaultdict(list)
    for index, x in enumerate(sorted(points)):
        r = rough_moduli[index % len(rough_moduli)]
        rows[r, x % (smooth * r)].append(x)
    checks = 0
    for ((r, _), xs), ((t, _), ys) in combinations(rows.items(), 2):
        rough = gcd(r, t)
        residues = {x * x % rough for x in range(rough)}
        full = {x * x % (smooth * rough) for x in range(smooth * rough)}
        for x, y in product(xs, ys):
            gap = abs(x - y)
            assert gap % smooth == 0
            assert (gap % (smooth * rough) in full) == (gap % rough in residues)
            checks += 1
    return checks


def check_heterogeneous_expansion(points, smooth, rough_moduli, primes):
    ordered = sorted(points)
    assigned = {x: rough_moduli[i % len(rough_moduli)] for i, x in enumerate(ordered)}
    characters = {}
    for p in primes:
        squares = {x * x % p for x in range(1, p)}
        characters[p] = tuple(0 if r == 0 else 1 if r in squares else -1 for r in range(p))

    direct = conflicts = 0
    for x, y in combinations(ordered, 2):
        r, t = assigned[x], assigned[y]
        shared = [p for p in primes if gcd(r, t) % p == 0]
        modulus = smooth * gcd(r, t)
        same_row = r == t and (y - x) % modulus == 0
        is_conflict = not same_row and any(a * a % modulus == (y - x) % modulus for a in range(modulus))
        conflicts += is_conflict
        if all(characters[p][(y - x) % p] == 1 for p in shared):
            assert is_conflict
            direct += 1 << len(shared)

    expanded = 0
    terms = 0
    for term in product((0, 1, 2), repeat=len(primes)):
        q = prod(p for p, option in zip(primes, term) if option)
        ordinary = [p for p, option in zip(primes, term) if option == 1]
        delta = [p for p, option in zip(primes, term) if option == 2]
        subfamily = [x for x in ordered if assigned[x] % q == 0]
        expanded += (-1) ** len(delta) * sum(
            prod(characters[p][(y - x) % p] for p in ordinary)
            for x, y in combinations(subfamily, 2) if all((y - x) % p == 0 for p in delta)
        )
        terms += 1
    assert expanded == direct <= (1 << len(primes)) * conflicts
    return terms


if __name__ == "__main__":
    capacities, hosts = exact_intervals(67)
    cases = caps = crt = spectral = selections = selected = heterogeneous = 0
    for smooth, n in product((1, 4, 8, 9, 12, 25), (16, 23, 35, 47)):
        primes = tuple(p for p in (3, 5, 7, 11, 13) if gcd(p, smooth) == 1)[:2]
        q = prod(primes)
        points = same_smooth_cell(hosts[n], smooth, smooth - 1)
        square_step = smooth * squarefree_part(smooth)
        width = square_step * n
        for rough in (1, *primes, q):
            caps += check_window_caps(points, width, smooth, rough, capacities)
        local, _ = check_ordered(points, width, primes)
        spectral += local
        rough_moduli = (primes[0], primes[1], q)
        crt += check_crt_rows(points, smooth, rough_moduli)
        heterogeneous += check_heterogeneous_expansion(points, smooth, rough_moduli, primes)
        local, nonempty = check_common_factor_step(
            points, tuple(smooth * r for r in rough_moduli), primes
        )
        selections += local
        selected += nonempty
        cases += 1
    print(f"{cases} genuine smooth cells; {caps} physical interval residue caps")
    print(f"{crt} mixed square CRT checks and {spectral} dyadic bilinear comparisons")
    print(f"{heterogeneous} heterogeneous CRT expansion terms before averaging")
    print(f"{selections} conditional rough-factor selection checks, {selected} with missed pairs")
