"""Check universal finite-width digit alphabets at a prime-square radix."""

from itertools import combinations, product

from bounded_transfer import first_failure, gap_obstructions, is_square


def plateau_alphabets(p, forbidden):
    """Enumerate all p-point alphabets after verifying the p-spacing bound."""
    assert set(range(1, p)) <= forbidden
    solutions = []

    def extend(points):
        if len(points) == p:
            solutions.append(points)
            return
        start = points[-1] + p if points else 0
        last = p * p - 1 - (p - len(points) - 1) * p
        for x in range(start, last + 1):
            if all(x - y not in forbidden for y in points):
                extend((*points, x))

    extend(())
    return solutions


def check_last_widths(p, first):
    radix = p * p
    for loss in range(1, p + 1):
        width = radix - loss
        mixed_distances = {d for d in range(1, radix)
                           if d % p and not is_square(d) and first[d][0] >= width}
        assert mixed_distances == {radix - u * u for u in range(1, (loss + 1) // 2 + 1)}
        if loss < p - 1:
            continue
        distances = mixed_distances | set(range(p, radix, p))
        triples = {(0, x, y) for x, y in combinations(sorted(distances), 2)
                   if y - x in distances and (x % p or y % p)}
        largest = radix - ((p - 1) // 2) ** 2
        expected = {(0, p, largest), (0, largest - p, largest)} if loss == p else set()
        assert triples == expected


def check_prime(p):
    radix = p * p
    width = radix // 4 + 1
    first = gap_obstructions(radix, radix)
    forbidden = {d for d in range(1, radix) if is_square(d)}
    forbidden.update(d for d, (t, _, _) in first.items() if t < width)
    # At p=3 two mixed alphabets attain the maximum at the quarter threshold.
    if p == 3:
        free = [s for k in range(radix + 1) for s in combinations(range(radix), k)
                if all(not is_square(y - x) for x, y in combinations(s, 2))]
        horizons = {s: failure[0] if (failure := first_failure(s, first)) else radix
                    for s in free}
        for m in range(1, radix + 1):
            valid = [s for s in free if horizons[s] >= m]
            maximum = max(map(len, valid))
            best = [s for s in valid if len(s) == maximum]
            mixed_count = sum(len({x % p for x in s}) > 1 for s in best)
            expected = (4, 5, 5) if m <= 2 else ((3, 5, 2) if m <= 6 else (3, 3, 0))
            assert (maximum, len(best), mixed_count) == expected
            if m == width:
                solutions = best
    else:
        solutions = plateau_alphabets(p, forbidden)
        assert solutions == [tuple(range(j, radix, p)) for j in range(p)]
    check_last_widths(p, first)
    assert first[radix - 1] == (radix - 1, 1 - radix, radix - 1)

    k = min((p - 1) // 2, 8)
    words = 0
    for bits in product((0, 1), repeat=k + 1):
        if len(set(bits)) == 1:
            continue
        digits = tuple(2 * p * j + bit for j, bit in enumerate(bits))
        assert all(not is_square(y - x) for x, y in combinations(digits, 2))
        horizons = [(p - abs(j - i)) ** 2 - (2 if j > i else -2)
                    for i in range(k + 1) if bits[i] == 0
                    for j in range(k + 1) if bits[j] == 1]
        assert first_failure(digits, first)[0] == min(horizons)
        words += 1
    mixed = [s for s in solutions if len({x % p for x in s}) > 1]
    print(f"p={p} P={radix} M={width} maximum={p} extremizers={len(solutions)} "
          f"mixed={len(mixed)} pair_horizon={radix - 1} triple_horizon={radix-p} "
          f"binary_words={words}")
    if p == 3:
        print(f"  mixed extremizers: {mixed}")


if __name__ == "__main__":
    for prime in (3, 7, 11, 19, 23, 31):
        check_prime(prime)
