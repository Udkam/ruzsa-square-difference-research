"""Integer-only verification of the small modular codes and their two flattenings."""

from itertools import combinations, product
from math import isqrt


def square_residues(m: int) -> set[int]:
    return {i * i % m for i in range(m)}


def square(value: int) -> bool:
    return isqrt(abs(value)) ** 2 == abs(value)


def verify_modular_code() -> None:
    m = 145
    code = (0, 18, 31, 44, 62, 75, 88, 106, 119, 132)
    differences = {min(y - x, m - (y - x)) for x, y in combinations(code, 2)}
    assert differences == {13, 18, 26, 31, 39, 44, 57, 62, 70}
    assert all(d not in square_residues(m) and (-d) % m not in square_residues(m) for d in differences)
    squares29 = square_residues(29)
    candidates = [x for x in range(29) if x not in squares29 and (x - 2) % 29 not in squares29]
    assert candidates == [10, 12, 14, 17, 19, 21]
    allowed = {(x, y) for x, y in combinations(candidates, 2) if (y - x) % 29 not in squares29}
    assert allowed == {(10, 12), (10, 21), (12, 14), (14, 17), (17, 19), (19, 21)}


def verify_flattenings() -> None:
    m = 145
    residues = square_residues(m)
    for multiplier in (2, 12):
        words = [(x, multiplier * x % m) for x in range(m)]
        assert all((x - z) % m not in residues or (y - w) % m not in residues
                   for (x, y), (z, w) in combinations(words, 2))
        integers = [x + m * y for x, y in words]
        edges = {(a, b) for a, b in combinations(range(m), 2) if square(integers[a] - integers[b])}
        expected = {(i, i + 64) for i in range(9, 73)} if multiplier == 2 else set()
        assert edges == expected
        assert len({endpoint for edge in edges for endpoint in edge}) == 2 * len(edges)
    assert 1741 + 145**2 * 4044 == 9221**2 and not square(4044)


def verify_digit_pair(p: int, exponent: int, nonresidue: int) -> None:
    width = p**exponent
    residues = square_residues(width)
    assert nonresidue % p not in square_residues(p)
    options = [
        [(u, nonresidue * u % p) for u in range(p)] if i % 2 == 0
        else list(product(range(p), repeat=2))
        for i in range(exponent)
    ]
    words = [(sum(p**i * pair[0] for i, pair in enumerate(digits)),
              sum(p**i * pair[1] for i, pair in enumerate(digits)))
             for digits in product(*options)]
    assert len(set(words)) == p**((exponent + 1) // 2 + 2 * (exponent // 2))
    assert all((a - c) % width not in residues or (b - d) % width not in residues
               for (a, b), (c, d) in combinations(words, 2))


if __name__ == "__main__":
    verify_modular_code()
    verify_flattenings()
    for parameters in ((5, 1, 2), (5, 2, 2), (5, 3, 2), (13, 1, 2), (29, 1, 2)):
        verify_digit_pair(*parameters)
    print("Modulus 145: modular optimum 10 certificate verified; 64 and 0 flattened edges")
    print("Paired codes checked at prime powers 5, 25, 125, 13, 29")
