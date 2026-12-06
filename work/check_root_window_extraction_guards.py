"""Check variable-period root windows, rough guards, and cubic reactivation."""

from fractions import Fraction
from itertools import combinations, product
from math import ceil, gcd, isqrt, lcm, prod

from check_stable_thin_wing_square_cuts import exact_intervals


def character(value, prime):
    if value % prime == 0:
        return 0
    return 1 if pow(value, (prime - 1) // 2, prime) == 1 else -1


def check_variable_guard_expansion(hosts):
    checked_pairs = checked_terms = 0
    prime_table = (5, 7, 11)
    for width in range(20, len(hosts)):
        points = sorted(hosts[width])
        guards = {x: {p for i, p in enumerate(prime_table) if (x + width) & (1 << i)}
                  for x in points}
        for x, y in combinations(points, 2):
            shared = sorted(guards[x] & guards[y])
            value = y - x
            rhs = 0
            for flags in product((0, 1), repeat=len(shared)):
                rhs += prod(character(value, p) - (value % p == 0)
                            for p, flag in zip(shared, flags) if flag)
                checked_terms += 1
            lhs = 2 ** len(shared) * all(character(value, p) == 1 for p in shared)
            assert lhs == rhs
            checked_pairs += 1
    return checked_pairs, checked_terms


def unit_roots(residue, prime, depth):
    roots = [r for r in range(1, prime) if (r * r - residue) % prime == 0]
    modulus = prime
    for _ in range(1, depth):
        larger = modulus * prime
        roots = [root + k * modulus for root in roots for k in range(prime)
                 if ((root + k * modulus) ** 2 - residue) % larger == 0]
        modulus = larger
    return sorted(roots)


def check_guarded_rootless_cluster(seed):
    depth = 14
    period = 3 ** depth
    step = period * (2 * 5 * 7) ** 2
    width = 40 * step
    root_limit = isqrt(width - 1)
    chosen_root = period // 3 + 1
    residue = chosen_root ** 2 % period
    assert min(unit_roots(residue, 3, depth)) > root_limit
    lift = (36 - residue) * pow(period, -1, 140) % 140
    shift = 20 * step + residue + period * lift
    assert shift % 4 == 0 and shift % 35 == 1
    early = [step * x for x in sorted(seed)]
    late = [shift + step * x for x in sorted(seed)]
    assert set(early).isdisjoint(late) and max(early + late) < width
    for x, y in combinations(sorted(early + late), 2):
        assert isqrt(y - x) ** 2 != y - x
    extra = (5, 7, 35)
    moduli = {point: 4 * period * extra[i % len(extra)]
              for i, point in enumerate(early + late)}
    accepted = 0
    for x, y in product(early, late):
        assert (y - x) % period == residue and (y - x) % 4 == 0
        for prime in (5, 7):
            if gcd(moduli[x], moduli[y]) % prime == 0:
                assert character(y - x, prime) == 1
        assert y - x > 3 * step
        accepted += 1
    return width, len(early), accepted


def aligned_pair(width, source, target, source_residue, target_residue, m, n):
    u_i, v_i = source
    u_j, v_j = target
    gap = v_j - u_i
    margin = min(v_i - u_i, v_j - u_j, gap) / 64
    source_center = u_i + 8 * margin
    target_center = v_j - 8 * margin
    gcd_period, shared_period = gcd(m, n), lcm(m, n)
    source_lo = ceil(width * (source_center - margin))
    source_hi = int(width * (source_center + margin))
    diff_lo = ceil(width * (target_center - source_center - margin))
    diff_hi = int(width * (target_center - source_center + margin))
    root_lo, root_hi = isqrt(diff_lo - 1) + 1, isqrt(diff_hi)
    root_residue = next(r for r in range(gcd_period)
                        if (r * r - target_residue + source_residue) % gcd_period == 0)
    root = root_lo + (root_residue - root_lo) % gcd_period
    assert root <= root_hi
    correction = (target_residue - root ** 2 - source_residue) // gcd_period
    lift = correction * pow(m // gcd_period, -1, n // gcd_period) % (n // gcd_period)
    residue = source_residue + lift * m
    x = source_lo + (residue - source_lo) % shared_period
    y = x + root ** 2
    assert x <= source_hi and width * u_i <= x < width * v_i
    assert width * u_j <= y < width * v_j
    assert x % m == source_residue and y % n == target_residue
    return x, y


def check_future_activation():
    intervals = [(Fraction(0), Fraction(1, 3)), (Fraction(1, 5), Fraction(2, 5)),
                 (Fraction(1, 3), Fraction(1, 2)), (Fraction(2, 3), Fraction(1))]
    cases = 0
    for m, n in product((2, 3, 4, 6, 8, 12, 16), repeat=2):
        common = gcd(m, n)
        squares = {root * root % common for root in range(common)}
        for source, target in product(intervals, repeat=2):
            gap = target[1] - source[0]
            if gap <= 0:
                continue
            margin = min(source[1] - source[0], target[1] - target[0], gap) / 64
            width = ceil(16 * max(common ** 2 * gap / margin ** 2, lcm(m, n) / margin))
            for left, right in product(range(m), range(n)):
                if (right - left) % common in squares:
                    aligned_pair(width, source, target, left, right, m, n)
                    cases += 1
    return cases


def check_cubic_witnesses():
    cubic_count = quadratic_count = 0
    for e in range(1, 17):
        modulus = 7 ** (2 * e)
        width = 4 * modulus + 1
        points = (2, 2 * modulus, 2 * modulus + 2, 4 * modulus)
        assert all(isqrt(y - x) ** 2 != y - x for x, y in combinations(points, 2))
        root = unit_roots(2, 7, 2 * e)[0]
        if root * 50 < modulus:
            continue
        cubic_count += 1
        source = (Fraction(2 * modulus, width), Fraction(4 * modulus, width))
        target = (Fraction(2, width), Fraction(2 * modulus + 2, width))
        assert Fraction(width * root ** 2, 2) >= Fraction(width * modulus ** 2, 5000)
        # At this width the true minimum root fits and a source multiple of modulus fits too.
        larger_width = width * (root ** 2 + modulus)
        x = ceil(larger_width * source[0] / modulus) * modulus
        y = x + root ** 2
        assert larger_width * source[0] <= x < larger_width * source[1]
        assert larger_width * target[0] <= y < larger_width * target[1]
        assert y % modulus == 2

        if root ** 2 > 3 * modulus:
            far_width = 3 * modulus + 1
            far_points = (2, modulus, 2 * modulus + 2, 3 * modulus)
            assert all(isqrt(y - x) ** 2 != y - x for x, y in combinations(far_points, 2))
            enlarged = 4 * root ** 2
            x = ceil(Fraction(enlarged, far_width)) * modulus
            y = x + root ** 2
            assert Fraction(enlarged * modulus, far_width) <= x < Fraction(enlarged * 3 * modulus, far_width)
            assert Fraction(enlarged * 2, far_width) <= y < Fraction(enlarged * (2 * modulus + 2), far_width)
            assert y % modulus == 2
            quadratic_count += 1
    return cubic_count, quadratic_count


if __name__ == "__main__":
    _, exact_hosts = exact_intervals(63)
    print("rough upgrade pairs and expansion terms", check_variable_guard_expansion(exact_hosts))
    print("guarded actual width, each cluster size, rootless accepted pairs", check_guarded_rootless_cluster(exact_hosts[18]))
    print("activated row-pair instances", check_future_activation())
    print("cubic and far quadratic witnesses", check_cubic_witnesses())
