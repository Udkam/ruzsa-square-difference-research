"""Check modular root lists, capped witnesses and concrete surviving pairs."""

from collections import Counter
from itertools import combinations, product
from math import isqrt


def square(n):
    return n > 0 and isqrt(n) ** 2 == n


def divisor_count(n):
    return sum(1 + (n != divisor * divisor) for divisor in range(1, isqrt(n) + 1)
               if n % divisor == 0)


def base25_seed():
    digits = [i + 5 * j for i in (0, 2) for j in range(5)]
    return {lo + 25 * middle + 625 * hi for lo, middle, hi in product(digits, repeat=3)}


def root_differences(m, d, width):
    lower = isqrt((m * width - 1) // 64) + 1
    upper = isqrt(m * width // 16)
    roots = [r for r in range(lower, upper + 1) if (r * r - d) % m == 0]
    differences = {(r * r - d) // m for r in roots}
    assert len(differences) == len(roots)
    assert differences
    assert all(0 < e < width // 2 and not square(e) and square(d + m * e)
               for e in differences)
    return differences


def capped_pairs(old, differences, m, direction):
    codegrees = Counter(abs(a - b) for a, b in combinations(differences, 2))
    assert all(count <= divisor_count(m * difference) for difference, count in codegrees.items())
    codegree = max(codegrees.values(), default=1)
    numerator = len(differences) ** 2
    denominator = len(old) * codegree
    cap = (numerator + denominator - 1) // denominator
    assigned = {}
    used = Counter()
    for x in sorted(old):
        for e in differences:
            y = x + direction * e
            if y not in assigned:
                assigned[y] = x
                used[x] += 1
                if used[x] == cap:
                    break
    assert max(used.values()) <= cap
    assert all(used[x] == cap or all(x + direction * e in assigned for e in differences)
               for x in old)
    return assigned, sum(codegrees.values())


def blocked(y, z, assigned):
    x = assigned[y]
    return (y != z and (square(abs(y - z)) or square(abs(x - z)) or
                        (z in assigned and (x == z or y == assigned[z] or x == assigned[z]))))


def check_fixture(m, d, width, old, direction):
    differences = root_differences(m, d, width)
    assigned, differences_checked = capped_pairs(old, differences, m, direction)
    assert all(0 <= y < width for y in assigned)
    candidates = sorted(assigned)[::53][:40]
    marks = set(candidates)
    accepted = [y for y in candidates if not any(blocked(y, z, assigned) for z in marks)]
    assert accepted
    old_survivors = {x for x in old if not any(square(abs(x - z)) for z in marks)}
    new_survivors = {y for y in marks if not any(square(abs(y - z)) for z in marks)}
    support = old_survivors | new_survivors
    used = set()
    for y in accepted:
        x = assigned[y]
        assert x in support and y in support and x not in used and y not in used
        assert square(d + m * abs(x - y))
        used.update((x, y))
    return len(differences), differences_checked, len(accepted)


def main():
    width = 65_536
    old = base25_seed()
    assert not any(square(abs(a - b)) for a, b in combinations(old, 2))
    totals = [0, 0, 0]
    for q, d in ((2, 1), (3, -2), (4, 4), (5, -9), (6, 13), (7, -12)):
        for direction in (-1, 1):
            anchors = old if direction == 1 else {width - 1 - x for x in old}
            for index, count in enumerate(check_fixture(q * q, d, width, anchors, direction)):
                totals[index] += count
    print(f"{totals[0]} roots, {totals[1]} codegree factorizations, "
          f"{totals[2]} surviving disjoint pairs across twelve signed fixtures")


if __name__ == "__main__":
    main()
