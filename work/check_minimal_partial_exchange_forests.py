"""Verify minimal gains and their exterior-rooted square forests."""
from collections import deque
from itertools import combinations
from math import isqrt
from random import Random

from check_wide_exchange_paths import maximum_independent


def adjacent(a, b):
    distance = abs(a - b)
    return distance > 0 and isqrt(distance) ** 2 == distance


def verify_forest(chosen, neighbors, length, gain):
    blocked = set().union(*(neighbors[x] for x in chosen))
    matched_old = {}

    def augment(new_point, seen):
        for old_point in sorted(neighbors[new_point]):
            if old_point in seen:
                continue
            seen.add(old_point)
            previous = matched_old.get(old_point)
            if previous is None or augment(previous, seen):
                matched_old[old_point] = new_point
                return True
        return False

    for new_point in sorted(chosen):
        added = augment(new_point, set())
        if new_point < length:
            assert added
    assert set(matched_old) == blocked
    roots = chosen - set(matched_old.values())
    assert len(roots) == gain
    assert all(root >= length for root in roots)

    reached = set(roots)
    queue = deque(sorted(roots))
    labels = set()
    while queue:
        parent = queue.popleft()
        for old_point in neighbors[parent]:
            child = matched_old[old_point]
            if child not in reached:
                assert old_point not in labels
                assert adjacent(parent, old_point) and adjacent(child, old_point)
                labels.add(old_point)
                reached.add(child)
                queue.append(child)
    assert reached == chosen
    assert labels == blocked


def verify_exact_intervals():
    rng = Random(270821)
    witnesses = internal = multiple_roots = 0
    for length in range(3, 21):
        for old in maximum_independent(range(length), all_optima=True):
            candidates = sorted(set(range(length + 6)) - set(old))
            for _ in range(5):
                chosen_pool = sorted(rng.sample(candidates, min(len(candidates), 8)))
                neighbors = {x: {a for a in old if adjacent(a, x)} for x in chosen_pool}
                smaller = [(set(), 0)]
                for size in range(1, len(chosen_pool) + 1):
                    for positions in combinations(chosen_pool, size):
                        if any(adjacent(x, y) for x, y in combinations(positions, 2)):
                            continue
                        chosen = set(positions)
                        gain = size - len(set().union(*(neighbors[x] for x in positions)))
                        if gain >= 1 and not any(
                            previous_gain >= gain and previous < chosen
                            for previous, previous_gain in smaller
                        ):
                            verify_forest(chosen, neighbors, length, gain)
                            witnesses += 1
                            internal += any(x < length for x in chosen)
                            multiple_roots += gain > 1
                        smaller.append((chosen, gain))
    assert witnesses > 0 and internal > 0 and multiple_roots > 0
    print(f"{witnesses} minimal witnesses, {internal} with internal positions, "
          f"{multiple_roots} with multiple roots")


def verify_long_paths():
    pair_checks = 0
    for prime_factor in (11, 17, 31, 127, 509, 1009, 4027, 65537):
        step = 5 * prime_factor
        root = (step - 1) // 2
        length = 3 * root**2 // 2
        width = isqrt(isqrt(length**3))
        count = min(isqrt(root) // 2, width // (3 * step))
        assert count > 0
        for phase in range(5):
            shift = (phase - length) % 5
            old = [length + shift - root**2 + i * step for i in range(count)]
            new = [length + shift + j * step for j in range(count + 1)]
            assert all(0 <= x < length for x in old)
            assert all(length <= y < length + width and y % 5 == phase for y in new)
            assert all(not adjacent(u, v) for u, v in combinations(old, 2))
            assert all(not adjacent(u, v) for u, v in combinations(new, 2))
            for i, x in enumerate(old):
                for j, y in enumerate(new):
                    assert adjacent(x, y) == (j == i or j == i + 1)
                    pair_checks += 1
            for missing in range(len(new)):
                matching = [
                    (y, old[j if j < missing else j - 1])
                    for j, y in enumerate(new) if j != missing
                ]
                assert len({x for _, x in matching}) == count
                assert all(adjacent(x, y) for y, x in matching)
    print(f"{pair_checks} exact long-path cross pairs checked")


if __name__ == "__main__":
    verify_exact_intervals()
    verify_long_paths()
