"""Check square-tangent phase cuts and a complete table on a true exact host."""

from math import isqrt

from check_first_square_capacity_increment import clique_search


def tangent_square(root):
    floor = isqrt(2 * root)
    return min((floor**2, (floor + 1)**2), key=lambda value: abs(value - 2 * root))


def centered_residual(x, y, root, a, b):
    row_value = x - 2 * root * a + a**2
    column_value = y - root**2 - 2 * root * b - b**2
    return column_value - row_value + 2 * a * b


def check_phase_cuts():
    count = 0
    for base in range(30, 75):
        modulus = tangent_square(base)
        for offset in range(-3, 4):
            root = base + offset
            for residual in (-6, -3, -1, 1, 3, 6):
                correction = residual + (2 * base - modulus) * offset + offset**2
                assert abs(correction) < modulus
                for x in (0, 3 * modulus + 1, 4 * modulus - 1):
                    y = x + root**2 + residual
                    failures = 0
                    for cut in range(modulus):
                        a = (x - cut) // modulus
                        b = (y - base**2 - cut) // modulus
                        if b - a != offset:
                            failures += 1
                            continue
                        assert centered_residual(x, y, base, a, b) == residual
                    assert failures == abs(correction)
                    count += 1
    return count


def check_exact_table():
    host = (2, 5, 7, 10, 12, 15, 22, 29, 36, 42, 49, 55, 57, 60, 63, 68,
            70, 75, 81, 87, 89, 92, 94)
    width = 95
    _, _, exists = clique_search(width)
    assert exists(sum(1 << x for x in host), len(host))
    assert not exists((1 << width) - 1, len(host) + 1)

    low, high = (2, 12, 22), (29, 36, 49)
    base, cut = 4, 0
    modulus = tangent_square(base)
    assert set(low + high).issubset(host) and modulus == 9
    roots, errors = [], []
    for x in low:
        a = (x - cut) // modulus
        root_row, error_row = [], []
        for y in high:
            b = (y - base**2 - cut) // modulus
            root = base + b - a
            distance = y - x
            floor = isqrt(distance)
            proposed = min((floor, floor + 1), key=lambda value: abs(distance - value**2))
            residual = distance - root**2
            assert proposed == root and 0 < abs(residual) <= 2
            assert centered_residual(x, y, base, a, b) == residual
            root_row.append(root)
            error_row.append(residual)
        roots.append(root_row)
        errors.append(error_row)
    assert roots == [[5, 6, 7], [4, 5, 6], [3, 4, 5]]
    assert errors == [[2, -2, -2], [1, -1, 1], [-2, -2, 2]]
    mixed = [[errors[i][j] - errors[i][0] - errors[0][j] + errors[0][0]
              for j in (1, 2)] for i in (1, 2)]
    assert mixed == [[2, 4], [4, 8]]
    assert mixed[0][0] * mixed[1][1] == mixed[0][1] * mixed[1][0]
    return width, len(host), mixed


if __name__ == "__main__":
    cases = check_phase_cuts()
    width, size, matrix = check_exact_table()
    print(f"Verified {cases} integer phase-cut profiles and D({width}) = {size}.")
    print(f"Exact mixed residual table: {matrix}.")
