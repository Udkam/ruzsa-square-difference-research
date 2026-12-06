from math import isqrt
from random import Random


def unit_squares(p):
    return {s * s % p**2: s for s in range(1, p**2) if s % p}


def check_lifts():
    random = Random(261126)
    layouts = residues = roots = 0
    for p in (3, 5, 7, 11, 13):
        modulus = p * p
        square_roots = unit_squares(p)
        for spread in (0, 1, 3):
            width = 4096 * modulus * (spread + 1) ** 2
            first_root = isqrt(modulus * width // 4)
            last_root = isqrt(modulus * width // 2)
            assert 4 * first_root**2 == modulus * width
            for size in (2, modulus // 2, modulus):
                chosen = sorted(random.sample(range(modulus), size))
                phases = {a: random.randrange(spread + 1) for a in chosen}
                representatives = {}
                for a in chosen:
                    for b in chosen:
                        difference = (b - a) % modulus
                        if difference in square_roots:
                            representatives[difference] = (a, b)
                seen = set()
                for residue, (a, b) in representatives.items():
                    c = square_roots[residue]
                    start = first_root + (c - first_root) % modulus
                    count = 0
                    for s in range(start, last_root + 1, modulus):
                        quotient, remainder = divmod(s * s - (b - a), modulus)
                        assert remainder == 0
                        gap = quotient - (phases[b] - phases[a])
                        assert width <= 5 * gap <= 3 * width
                        assert isqrt(gap) ** 2 != gap
                        assert gap not in seen
                        seen.add(gap)
                        assert (b + modulus * (gap + phases[b])) - (
                            a + modulus * phases[a]
                        ) == s * s
                        count += 1
                    assert count >= isqrt(width) // (6 * p)
                    residues += 1
                    roots += count
                layouts += 1
    print(f"{layouts} layouts, {residues} unit-square residues, {roots} distinct quotient gaps")


if __name__ == "__main__":
    check_lifts()
