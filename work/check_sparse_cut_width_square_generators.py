"""Check macro-digit square collisions and the missing-word entropy budget."""

from decimal import Decimal, getcontext
from itertools import combinations_with_replacement, product
from math import isqrt

from check_bounded_width_square_word_generators import evaluate, find_gadgets


def pad_digits(value, length):
    digits = []
    for _ in range(length):
        value, digit = divmod(value, 9)
        digits.append(digit)
    assert value == 0 and set(digits) <= {0, 2, 5, 8}
    return tuple(digits)


def check_coarse_paths():
    _, gadgets = find_gadgets()
    exponents = (2, 8, 32, 128)
    events = {x + y: 1 if x == y else 2
              for x, y in combinations_with_replacement(exponents, 2)}
    width = 3
    words_checked = state_tests = max_internal_width = 0
    for step in (6, 7, 9):
        start = 5
        block_count = 2 * (max(events) + 3)
        x = [(0,) * step for _ in range(block_count)]
        y = x.copy()
        local = {}
        for coefficient, (u, v) in gadgets.items():
            local[coefficient] = pad_digits(evaluate(u, 729), step), pad_digits(evaluate(v, 729), step)
        for index, coefficient in events.items():
            x[2 * index], y[2 * index] = local[coefficient]
        flat_x = [0] * start + [digit for block in x for digit in block]
        flat_y = [0] * start + [digit for block in y for digit in block]
        delta = evaluate(flat_x, 9) - evaluate(flat_y, 9)
        assert delta == 9 ** start * (49 * sum(9 ** (2 * step * e) for e in exponents)) ** 2
        assert isqrt(delta) ** 2 == delta
        max_internal_width = max(max_internal_width, 2 * width * 4 ** (step - 1))
        words_checked += 1

        def move(coarse_states, macros):
            for i, digits in enumerate(macros):
                # In the expanded model a path stores the current macro prefix
                # and an arbitrary redundant bit, discarded at the next cut.
                paths = {(state, (), flag) for state in coarse_states for flag in (0, 1)}
                for digit in digits:
                    paths = {(state, prefix + (digit,), flag) for state, prefix, flag in paths}
                pick = i // 2 if i % 2 == 0 else -1
                extra = 0
                if pick in events:
                    coefficient = events[pick]
                    left, right = local[coefficient]
                    if digits == left:
                        extra = toggles[coefficient - 1]
                    elif digits == right:
                        extra = toggles[coefficient + 1]
                flip = (i * i // 11) % 2 ^ extra
                coarse_states = {
                    (((state - i) % width % 2) ^ flip) + i + 1
                    for state, prefix, _ in paths if prefix == digits
                }
                coarse_states = {state % width for state in coarse_states}
            return coarse_states

        for toggles in product((0, 1), repeat=4):
            for mask in range(1 << width):
                start_states = {state for state in range(width) if mask >> state & 1}
                assert move(start_states, x) == move(start_states, y)
                state_tests += 1
    return words_checked, state_tests, max_internal_width


def bernoulli_kl(p, q):
    first = p * (p / q).ln() if p else 0
    second = (1 - p) * ((1 - p) / (1 - q)).ln() if p != 1 else 0
    return first + second


def check_mixed_deficits():
    getcontext().prec = 60
    error = Decimal("1e-56")
    cases = 0
    for size in (8, 16, 27):
        uniform = Decimal(1) / size
        for tail_factors in product((0, 1, 2), repeat=4):
            weights = [Decimal(i) / 10 for i in (1, 2, 3, 4)]
            tails = [uniform * factor / 2 for factor in tail_factors]
            actual_masses = [tail * Decimal("0.75") for tail in tails]
            actual_kl = sum(weight * bernoulli_kl(p, uniform)
                            for weight, p in zip(weights, actual_masses))
            mean_tail = sum(weight * tail for weight, tail in zip(weights, tails))
            assert actual_kl + error >= bernoulli_kl(min(mean_tail, uniform), uniform)
            cases += 1
    return cases


if __name__ == "__main__":
    square_words, state_tests, internal_width = check_coarse_paths()
    entropy_tests = check_mixed_deficits()
    print(f"{square_words} exact real square witnesses for AP step 6, 7, and 9.")
    print(f"{state_tests} terminal subset tests at width-three cuts.")
    print(f"Expanded intermediate state capacity up to {internal_width}.")
    print(f"{entropy_tests} high-precision missing-word entropy checks.")
