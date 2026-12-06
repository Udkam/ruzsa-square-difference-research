"""Check a ranked modulus-nine lift of a three-dimensional finite-field sphere."""

from itertools import combinations, product
from math import isqrt


def square(value):
    return value >= 0 and isqrt(value) ** 2 == value


def contains_three_translates(points):
    seen = {}
    for first, second, third in combinations(sorted(points), 3):
        shape = (second - first, third - first)
        seen[shape] = seen.get(shape, 0) + 1
        if seen[shape] == 3:
            return True
    return False


def main():
    modulus, prime = 9, 7
    low = (0, 2, 3, 5, 6, 8)
    rank = {r: int(r % 3 == 2) for r in low}
    residues = {j * j % modulus for j in range(modulus)}
    for r, s in product(low, repeat=2):
        if r != s and (s - r) % modulus in residues:
            assert rank[s] < rank[r]
    assert len({r % prime for r in low}) == len(low)

    selected = {}
    candidates = edges = 0
    for r in low:
        items = []
        for y, z in product(range(prime), repeat=2):
            if (r * r + y * y + z * z) % prime == 1:
                items.append((y + 2 * prime * z, y, z))
        candidates += len(items)
        edges += sum(square(abs(a[0] - b[0])) for a, b in combinations(items, 2))
        keep = []
        for high, y, z in sorted(items):
            if all(not square(high - other) for other in keep):
                keep.append(high)
                location = r + 4 * modulus * (4 * prime**2 * rank[r] + high)
                assert location not in selected
                selected[location] = (r % prime, y, z)
    assert len(set(selected.values())) == len(selected)
    assert all(not square(abs(x - y)) for x, y in combinations(selected, 2))
    assert not contains_three_translates(selected)
    sums = {}
    for x, y in product(selected, repeat=2):
        key = x + y
        image = tuple((a + b) % prime for a, b in zip(selected[x], selected[y]))
        assert sums.setdefault(key, image) == image
    print(f"{candidates} sphere candidates, {edges} same-row square edges")
    print(f"{len(selected)} retained points, maximum {max(selected)}")
    print(f"{len(selected) ** 2} ordered pair sums and all triples checked")


if __name__ == "__main__":
    main()

