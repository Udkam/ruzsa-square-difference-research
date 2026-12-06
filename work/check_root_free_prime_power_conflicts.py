"""Integer checks for deep prime-power conflicts without an available root."""

from collections import Counter
from itertools import combinations
from math import isqrt

from check_stable_thin_wing_square_cuts import exact_intervals


def square_valuation(difference, prime):
    valuation = 0
    unit = difference
    while unit % prime == 0:
        valuation += 1
        unit //= prime
    if valuation % 2:
        return None
    if prime == 2:
        return valuation if unit % 8 == 1 else None
    return valuation if pow(unit, (prime - 1) // 2, prime) == 1 else None


def unit_roots_in_absent_band(prime, modulus, root_limit):
    if prime == 2:
        half = modulus // 2
        return set(range(root_limit + 1, half - root_limit)) | set(
            range(half + root_limit + 1, modulus - root_limit)
        )
    return set(range(root_limit + 1, modulus - root_limit))


def check_root_orbits():
    orbit_checks = absent_shells = valuation_checks = 0
    for prime, depths in ((2, range(3, 8)), (3, range(1, 6)), (5, range(1, 5)), (7, range(1, 4))):
        for exponent in depths:
            modulus = prime ** exponent
            roots = {}
            for root in range(1, modulus):
                if root % prime:
                    roots.setdefault(root * root % modulus, set()).add(root)
            unit_root_count = 4 if prime == 2 else 2
            for residue, orbit in roots.items():
                assert len(orbit) == unit_root_count
                for root_limit in (0, 1, 2, modulus // unit_root_count - 1,
                                   modulus // unit_root_count, modulus // unit_root_count + 1):
                    if root_limit < 0:
                        continue
                    absent_band = unit_roots_in_absent_band(prime, modulus, root_limit)
                    assert (min(orbit) > root_limit) == (orbit <= absent_band)
                    assert not (orbit & absent_band) or orbit <= absent_band
                    absent_shells += min(orbit) > root_limit
                    orbit_checks += 1

            squares = {root * root % modulus for root in range(modulus)}
            stable_stride = modulus // 4 if prime == 2 else modulus
            for difference in range(1, 3 * modulus):
                if difference % stable_stride:
                    assert (difference % modulus in squares) == (square_valuation(difference, prime) is not None)
                    valuation_checks += 1
    return orbit_checks, absent_shells, valuation_checks


def check_complete_period_cancellation():
    periods = checked_translates = 0
    for prime, depths in ((2, range(4, 10)), (3, range(2, 7)), (5, range(2, 5)), (7, range(2, 4))):
        shallow = 8 if prime == 2 else prime
        shallow_labels = {root * root % shallow for root in range(1, shallow) if root % prime}
        for exponent in depths:
            modulus = prime ** exponent
            orbit_step = modulus // 4 if prime == 2 else modulus // prime
            for target in shallow_labels:
                roots = {r for r in range(modulus) if r * r % shallow == target}
                counts = Counter(r * r % modulus for r in roots)
                packet_width = modulus // prime
                # A cyclotomic packet contains equal counts at all primitive phase shifts.
                for start in range(packet_width):
                    assert len({counts[start + digit * packet_width] for digit in range(prime)}) == 1
                for root in roots:
                    shifted = (root + orbit_step) % modulus
                    assert shifted in roots
                    phase_shift = (shifted * shifted - root * root) % modulus
                    if prime == 2:
                        assert phase_shift == modulus // 2
                    else:
                        assert phase_shift % packet_width == 0 and phase_shift != 0
                    checked_translates += 1
                periods += 1
    return periods, checked_translates


def ramanujan_prime_power(value, modulus, prime):
    if modulus == 1:
        return 1
    preceding = modulus // prime
    return modulus * (value % modulus == 0) - preceding * (value % preceding == 0)


def check_true_hosts(hosts):
    natural_cases = conductor_terms = invisible_far_pairs = 0
    examples = []
    for width in range(23, len(hosts), 2):
        root_limit = isqrt(width - 1)
        pairs = list(combinations(sorted(hosts[width]), 2))
        differences = Counter(y - x for x, y in pairs if 2 * (y - x) > width)
        for prime in (2, 3, 5, 7):
            modulus = prime
            divisors = [1, prime]
            while modulus * prime <= width:
                modulus *= prime
                divisors.append(modulus)
            root_histogram = Counter(root * root % modulus for root in range(1, root_limit + 1))
            visible_weight = sum(count * root_histogram[difference % modulus]
                                 for difference, count in differences.items())
            numerator = 0
            for h in divisors:
                contribution = sum(
                    count * ramanujan_prime_power(root * root - difference, h, prime)
                    for difference, count in differences.items()
                    for root in range(1, root_limit + 1)
                )
                numerator += contribution
                conductor_terms += 1
            assert numerator == modulus * visible_weight
            invisible = 0
            for difference, count in differences.items():
                valuation = square_valuation(difference, prime)
                if valuation is None:
                    continue
                t = valuation // 2
                quotient_modulus = modulus // prime ** valuation
                if quotient_modulus < (8 if prime == 2 else prime):
                    continue
                unit = difference // prime ** valuation
                child_root_limit = root_limit // prime ** t
                missing = difference % modulus not in root_histogram
                band = unit_roots_in_absent_band(prime, quotient_modulus, child_root_limit)
                band_roots = sum(r * r % quotient_modulus == unit % quotient_modulus for r in band)
                assert band_roots == (4 if prime == 2 else 2) * missing
                invisible += count * missing
            if invisible:
                examples.append((invisible, width, prime, modulus, len(hosts[width])))
            invisible_far_pairs += invisible
            natural_cases += 1
    return natural_cases, conductor_terms, invisible_far_pairs, max(examples)


if __name__ == "__main__":
    _, exact_hosts = exact_intervals(67)
    print("unit-root orbit tests, absent shells, stable valuations", check_root_orbits())
    print("complete restricted periods, phase translates", check_complete_period_cancellation())
    print("true hosts, conductor terms, invisible far pairs, largest example", check_true_hosts(exact_hosts))
