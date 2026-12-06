"""Check one-phase capacity and edit stability against actual integer square edges."""
from math import isqrt
from random import Random

from check_wide_exchange_paths import maximum_independent


def square(distance):
    return distance > 0 and isqrt(distance) ** 2 == distance


def square_degree(old, point):
    return sum(square(point - a) for a in old)


def divisor_bound(length):
    return max(sum(n % divisor == 0 for divisor in range(1, n + 1))
               for n in range(1, length + 1))


def verify_edit_stability():
    rng = Random(261126)
    checks = 0
    for length in (9, 12, 17, 22, 26, 29, 33):
        width = 10
        exterior = list(range(length, length + width))
        divisor_limit = divisor_bound(length)
        exterior_divisor_limit = divisor_bound(width)
        extrema = list(maximum_independent(range(length), all_optima=True))
        for _ in range(16):
            old = set(rng.choice(extrema))
            after = old - set(rng.sample(sorted(old), rng.randrange(len(old) + 1)))
            for a in rng.sample(range(length), rng.randrange(length + 1)):
                if all(not square(abs(a - b)) for b in after):
                    after.add(a)
            for region in (exterior, [y for y in exterior if y % 2 == 0],
                           [y for y in exterior if y % 5 == 2]):
                for first, second in ((old, after), (after, old)):
                    changed = second - first
                    inserted = len(changed)
                    for diameter in (1, 2, 3, 4):
                        size = maximum_independent(
                            y for y in region if square_degree(first, y) < diameter
                        )
                        for step in (2, 3, 5):
                            affected = sum(square_degree(changed, y) >= step for y in region)
                            if affected:
                                assert affected * (step**2 - inserted * exterior_divisor_limit) <= (
                                    inserted * (step - exterior_divisor_limit)
                                )
                            relaxed_size = maximum_independent(
                                y for y in region if square_degree(second, y) < diameter + step
                            )
                            assert (size - relaxed_size) * step * (step - 1) <= (
                                divisor_limit * inserted * (inserted - 1)
                            )
                            checks += 1
    print(f"{checks} exact edit-stability comparisons")


def verify_phase_shifts():
    rng = Random(70091)
    checks = 0
    for modulus, width in ((3, 36), (5, 61), (7, 106), (15, 470)):
        residue_square = {r * r % modulus for r in range(modulus)}
        max_root_classes = max(sum(r * r % modulus == a for r in range(modulus))
                               for a in residue_square)
        length = 2 * width + 7
        old = []
        for candidate in rng.sample(range(length), length):
            if all(not square(abs(candidate - a)) for a in old):
                old.append(candidate)
        short = width // 3
        shifts = range(0, short + 1, modulus)
        for phase in range(modulus):
            host = [y for y in range(length, length + width) if y % modulus == phase]
            left = [y for y in host if y < length + width - short]
            seed = set()
            for residue in range(phase, modulus * modulus, modulus):
                fibre = [y for y in left if y % (modulus * modulus) == residue]
                seed.update(next(maximum_independent(fibre, all_optima=True)))
            for a in old:
                low = isqrt(length - a - 1) + 1
                high = isqrt(length + width - 1 - a)
                hits = sum(square(y - a) for y in host)
                if (phase - a) % modulus not in residue_square:
                    assert hits == 0
                else:
                    assert hits <= max_root_classes * ((high - low) // modulus + 1)
                checks += 1
            for _ in range(16):
                bad = set(rng.sample(host, rng.randrange(len(host) + 1)))
                translated = [{x + shift for x in seed} for shift in shifts]
                for copy in translated:
                    assert copy <= set(host)
                best = min(translated, key=lambda copy: len(copy & bad))
                assert len(best & bad) * len(shifts) <= len(seed) * len(bad)
                assert all(not square(abs(a - b)) for a in best - bad for b in best - bad)
                checks += 1
    print(f"{checks} real phase and finite translate comparisons")


if __name__ == "__main__":
    verify_edit_stability()
    verify_phase_shifts()
