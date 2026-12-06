"""Check optimal coordinate phases and their actual whole-fibre neighbours."""

from fractions import Fraction
from itertools import combinations, product
from math import isqrt

from check_joint_real_crt_profiles_and_replacements import combine


def phase_masks(p):
    squares = {x * x % p for x in range(p)}
    return {(phase, direction): sum(1 << ((phase - direction * sq) % p) for sq in squares)
            for phase in range(p) for direction in (-1, 1)}


def survivor_count(weights, phases, p, masks):
    total = Fraction(0)
    for weight, left, right in weights:
        guarded = 0
        for i in left:
            guarded |= masks[phases[i], -1]
        for i in right:
            guarded |= masks[phases[i], 1]
        total += weight * Fraction(p - guarded.bit_count(), p)
    return total


def limiting_survivors(weights, phases):
    total = Fraction(0)
    for weight, left, right in weights:
        left_phases = {phases[i] for i in left}
        right_phases = {phases[i] for i in right}
        if not left_phases & right_phases:
            total += weight * Fraction(1, 1 << len(left_phases | right_phases))
    return total


def timed_types(gaps, end, inside):
    k = len(gaps) + 1
    all_indices = tuple(range(k))
    weights = [(end / 3, (), all_indices), (2 * end / 3, all_indices, ())]
    for cut, weight in enumerate(gaps, start=1):
        weights.append((weight, all_indices[:cut], all_indices[cut:]))
    weights.append((inside, (0,), (0,)))
    assert sum(w for w, _, _ in weights) == 1
    return weights


def check_two_window_formula():
    cases = 0
    for p in (3, 7, 11, 19, 43):
        masks = phase_masks(p)
        for end_num, gap_num in ((7, 2), (2, 7), (4, 4), (0, 9)):
            end, gap = Fraction(end_num, 10), Fraction(gap_num, 10)
            weights = timed_types((gap,), end, 1 - end - gap)
            expected = max(Fraction(p - 1, 2 * p) * end,
                           Fraction(p - 3, 4 * p) * end + Fraction(p + 1, 4 * p) * gap)
            actual = max(survivor_count(weights, (0, a), p, masks) for a in range(p))
            assert actual == expected
            cases += p
    return cases


def check_partition_laws():
    tested = 0
    for p, gaps in ((19, (Fraction(1, 8), Fraction(2, 8), Fraction(3, 8))),
                    (103, (Fraction(2, 8), Fraction(3, 8)))):
        end = Fraction(1, 8)
        k = len(gaps) + 1
        weights = timed_types(gaps, end, 1 - end - sum(gaps))
        crt_types = [(Fraction(2, 8), (0,), (k - 1,)),
                     (Fraction(1, 8), (k - 1,), (k - 2,)),
                     (Fraction(2, 8), (), (0,)),
                     (Fraction(3, 8), (1,), ())]
        masks = phase_masks(p)
        best_asymptotic = Fraction(0)
        error_bound = Fraction(k, 2 * isqrt(p)) + Fraction(k, p)
        for rest in product(range(p), repeat=k - 1):
            phases = (0, *rest)
            limiting = limiting_survivors(weights, phases)
            assert abs(survivor_count(weights, phases, p, masks) - limiting) <= error_bound
            assert abs(survivor_count(crt_types, phases, p, masks)
                       - limiting_survivors(crt_types, phases)) <= error_bound
            best_asymptotic = max(best_asymptotic, limiting)
            tested += 2
        expected = max((end + sum(sorted(gaps, reverse=True)[:r - 1])) / (1 << r)
                       for r in range(1, k + 1))
        assert best_asymptotic == expected
    return tested


def check_real_whole_fibres():
    p, aux, separator = 7, 25, 121
    windows = ((0, 500_000), (1_500_000, 2_000_000))
    aux_labels = (1, 6)
    macro = p * aux * separator
    old = []
    for residue in range(p):
        point = combine(0, aux, residue, p)
        point = combine(point, aux * p, 11 * residue, separator)
        old.append(750_000 + (point - 750_000) % macro)
    assert all(isqrt(abs(x - y)) ** 2 != abs(x - y) for x, y in combinations(old, 2))
    assert all(x % aux == 0 and windows[0][1] <= x < windows[1][0] for x in old)
    assert len({x % p for x in old}) == p
    squares = {r * r % p for r in range(p)}
    tests = 0
    minimum_loss = len(old)
    for phases in product(range(p), repeat=2):
        losses = set()
        for x in old:
            for i, ((low, high), sign) in enumerate(zip(windows, (-1, 1))):
                smallest = low - x if sign > 0 else x - high + 1
                largest = high - 1 - x if sign > 0 else x - low
                roots = range(isqrt(smallest - 1) + 1, isqrt(largest) + 1)
                actual = any((x + sign * r * r) % aux == aux_labels[i]
                             and (x + sign * r * r) % p == phases[i] for r in roots)
                modular = sign * (phases[i] - x) % p in squares
                assert actual == modular
                if actual:
                    losses.add(x)
                tests += 1
        minimum_loss = min(minimum_loss, len(losses))
    assert minimum_loss == p - (p + 1) // 4
    return tests, minimum_loss


if __name__ == "__main__":
    two = check_two_window_formula()
    general = check_partition_laws()
    integer, loss = check_real_whole_fibres()
    print(f"{two} exact two-window phase comparisons and {general} multiwindow partition checks.")
    print(f"{integer} genuine whole-fibre root tests; optimal coordinated deletion {loss}/7.")
