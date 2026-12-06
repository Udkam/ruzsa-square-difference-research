"""Check square bands directly on the prime lattice, including the exact n=3 case."""

from math import isqrt


def forbidden_steps(n, p, width):
    # x = p*k, 0 <= k < p*n. Enumerate actual roots independently of the lift.
    largest = p * (p * n - 1)
    return {
        diff // p
        for r in range(1, isqrt(largest + width) + 1)
        for offset in range(-width, width + 1)
        if 0 < (diff := r * r + offset) <= largest and diff % p == 0
    }


def maximum_matching(size, differences):
    assert all(d % 2 == 1 for d in differences)
    matched_to = {}

    def augment(x, seen):
        for d in differences:
            for y in (x - d, x + d):
                if not 0 <= y < size or y in seen:
                    continue
                seen.add(y)
                if y not in matched_to or augment(matched_to[y], seen):
                    matched_to[y] = x
                    return True
        return False

    return sum(augment(x, set()) for x in range(0, size, 2))


def check_witness(n, p, high_digits, width, available_digits):
    points = {p * a + b for a in high_digits for b in available_digits}
    steps = forbidden_steps(n, p, width)
    assert len(points) == len(high_digits) * len(available_digits)
    assert all(point + step not in points for point in points for step in steps)
    return len(points)


if __name__ == "__main__":
    for prime in (11, 19, 23, 31, 43, 47, 59):
        steps = forbidden_steps(3, prime, 1)
        assert steps == {prime - 2, prime, prime + 2}
        # By König's theorem, alpha = vertex count minus maximum matching size.
        exact = 3 * prime - maximum_matching(3 * prime, steps)
        lower = check_witness(3, prime, [0, 2], 1, range(2, prime))
        assert exact == lower == 2 * prime - 4
        print(f"n=3, p={prime}, maximum={exact}, slice upper bound={2 * prime}")

    seed = [0, 2, 5, 7, 10, 12, 15]
    assert all(b - a not in (1, 4, 9) for a in seed for b in seed)
    total = check_witness(16, 47, seed, 1, range(47 - 2 * (4 + 2)))
    print(f"n=16, p=47, constructed points={total}")
