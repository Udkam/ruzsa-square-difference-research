"""Check the square gadget, equal-rank resets, and layered state collisions."""

from itertools import combinations, combinations_with_replacement, permutations, product
from math import factorial, isqrt


def evaluate(digits, base):
    value = 0
    for digit in reversed(digits):
        value = base * value + digit
    return value


def find_gadgets():
    digits = (0, 2, 5, 8)
    assert all(isqrt(y - x) ** 2 != y - x for x, y in combinations(digits, 2))
    assert all(any(isqrt(y - x) ** 2 == y - x for x, y in combinations(host, 2))
               for host in combinations(range(9), 5))
    alphabet = {evaluate(word, 9) for word in product(digits, repeat=3)}
    differences = {214: None, 428: None, 3: None, 6: None}
    for x, y in product(sorted(alphabet), repeat=2):
        if x - y in differences and differences[x - y] is None:
            differences[x - y] = x, y
    assert all(pair is not None for pair in differences.values())
    gadgets = {}
    for coefficient in (1, 2):
        left = differences[214 * coefficient]
        right = differences[3 * coefficient]
        gadgets[coefficient] = (left[0], right[0]), (left[1], right[1])
    return alphabet, gadgets


def min_rank(layers, width):
    maps = {tuple(range(width))}
    for layer in layers:
        maps = {tuple(transition[state] for state in current)
                for current in maps for transition in layer}
    return min(len(set(mapping)) for mapping in maps)


def check_rank_descent():
    width, branching = 3, 3
    layers = [[(0, 1, 2), (1, 2, 0)] for _ in range(2 * branching ** width)]
    layers[0] = [(0, 0, 0), (1, 1, 1)]
    layers[18] = [(0, 0, 2), (1, 1, 0)]
    seen = []
    while True:
        rank = min_rank(layers, width)
        seen.append(rank)
        size = len(layers) // branching
        blocks = [layers[i:i + size] for i in range(0, len(layers), size)]
        ranks = [min_rank(block, width) for block in blocks]
        if all(candidate == rank for candidate in ranks):
            break
        layers = blocks[next(i for i, candidate in enumerate(ranks) if candidate > rank)]
    assert seen == [1, 2, 3] and size == 2
    return len(seen)


def check_group_periods():
    width = 3
    period = factorial(width)
    identity = tuple(range(width))
    count = 0
    for diagonal, off_diagonal in product(permutations(identity), repeat=2):
        image = identity
        for j in range(period ** 2):
            for _ in range(j):
                image = tuple(off_diagonal[state] for state in image)
            image = tuple(diagonal[state] for state in image)
        assert image == identity
        count += 1
    return count


def check_layered_collisions(alphabet, gadgets):
    base, width = 729, 3
    exponents = (2, 8, 32, 128)
    events = {a + b: 1 if a == b else 2
              for a, b in combinations_with_replacement(exponents, 2)}
    assert [events[i] for i in sorted(events)] == [1, 2, 1, 2, 2, 1, 2, 2, 2, 1]
    assert len(events) == 10 and all(i % 2 == 0 for i in events)
    length = 2 * (max(events) + 3)
    baseline = [min(alphabet)] * length
    words = [baseline.copy(), baseline.copy()]
    for block, coefficient in events.items():
        u, v = gadgets[coefficient]
        words[0][2 * block:2 * block + 2] = u
        words[1][2 * block:2 * block + 2] = v
        baseline[2 * block] = min(alphabet - {u[0], v[0]})
    for i in range(length):
        if i // 2 not in events:
            assert words[0][i] == words[1][i] == baseline[i]

    delta = evaluate(words[0], base) - evaluate(words[1], base)
    root = 49 * sum(base ** (2 * exponent) for exponent in exponents)
    assert delta == root ** 2 and isqrt(delta) == root

    checked = 0
    for toggles in product((0, 1), repeat=4):
        def terminal(word, initial):
            state = initial
            for i, letter in enumerate(word):
                flip = (i * i // 7) % 2
                if i % 2 == 0 and i // 2 in events:
                    coefficient = events[i // 2]
                    x, y = gadgets[coefficient]
                    if letter == x[0]:
                        flip ^= toggles[coefficient - 1]
                    elif letter == y[0]:
                        flip ^= toggles[coefficient + 1]
                decoded = (state - i) % width
                logical = decoded if decoded < 2 else 0
                state = ((logical ^ flip) + i + 1) % width
            return state

        for initial in range(width):
            assert terminal(words[0], initial) == terminal(words[1], initial)
            checked += 1
    return len(events), checked


if __name__ == "__main__":
    alphabet, gadgets = find_gadgets()
    levels = check_rank_descent()
    periods = check_group_periods()
    events, collisions = check_layered_collisions(alphabet, gadgets)
    print(f"True D(9)=4 alphabet and four macro-digit differences verified; {levels} minimum-rank levels.")
    print(f"{periods} noncommutative permutation-period checks.")
    print(f"{events} exact integer square gadget blocks and {collisions} real layered terminal-state tests.")
