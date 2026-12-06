from itertools import combinations
from math import isqrt
from random import Random


def square(gap):
    return gap > 0 and isqrt(gap) ** 2 == gap


def edges(points):
    return {(a, b) for a, b in combinations(sorted(points), 2) if square(b - a)}


def low_labels(q_power, rng, count):
    alphabet = (0, 2, 8, 14, 77, 79, 85, 96, 103, 109, 111, 181)
    labels = {0}
    while len(labels) < count:
        labels.add(sum(
            (rng.choice(alphabet) + 205 * rng.randrange(205)) * 42_025 ** i
            for i in range(q_power)
        ))
    return labels


def check_layout(p, q_power, seed_number):
    rng = Random(seed_number)
    q = 205 ** q_power
    lattice = p * q
    k = lattice // 25
    if k % 7 == 0:
        k += 1
    root = lattice * k
    distance = root ** 2
    n = 6 * distance
    h = isqrt(isqrt(n ** 3))
    v = h // (200 * lattice ** 2)
    assert v > 0 and lattice * root > h
    top = [x for x in (0, 2, 5, 7, 10, 12, 15, 17, 20, 22) if x < v]
    assert not edges(top)
    labels = low_labels(q_power, rng, 20)
    translations = {p * p * (a + 49 * q * q * z) for a in labels for z in top}
    assert len(translations) == len(labels) * len(top)

    start = h + rng.randrange(1000)
    old = {start + step * 101 for step in range(38)}
    assert not edges(old) and min(old) >= h and max(old) < n
    signed_squares = {d % p for r in range(p) for d in (r * r, -r * r)}
    phase, common = max(
        ((phase, {a for a in old if (a - phase) % p not in signed_squares})
         for phase in range(p)),
        key=lambda item: len(item[1]),
    )
    assert len(common) * p >= len(old) * (p - len(signed_squares))

    paths = [tuple(phase + x + scale * distance for scale in (0, 1, 5, 6))
             for x in translations]
    red = {row[i] for row in paths for i in (0, 2)}
    blue = {row[i] for row in paths for i in (1, 3)}
    assert len(red) == len(blue) == 2 * len(paths) and not (red & blue)
    assert not (common & (red | blue))
    assert min(red) >= 0 and max(red) < n
    assert min(blue) >= h and max(blue) < n + h
    assert all(a < h <= b < c < n <= d for a, b, c, d in paths)
    expected = {(x, y) for row in paths for x, y in zip(row, row[1:])}
    all_points = red | blue | common
    assert edges(all_points) == expected
    for band in (distance, 4 * distance):
        phase_gap = min((n - band) % (2 * band), (band - n) % (2 * band))
        assert phase_gap > h
        assert all(not all(y - x == band for x, y in zip(row, row[1:])) for row in paths)
    return len(paths), len(all_points) * (len(all_points) - 1) // 2


if __name__ == "__main__":
    results = [check_layout(p, j, seed) for p, j in ((105, 1), (15, 2), (21, 2))
               for seed in range(9)]
    print(f"Integer layouts: {len(results)}")
    print(f"Isolated alternating paths: {sum(m for m, _ in results)}")
    print(f"All physical point pairs tested: {sum(k for _, k in results)}")
