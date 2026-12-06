from math import cos, fsum, pi, sin


def averaged_pair_weight(m, a, u, b, v, squares):
    difference = (b - a) % m
    low = m * (v - u) + difference
    return (m - difference) * (abs(low) in squares) + difference * (abs(low - m) in squares)


def carry_symbol(m, roots, j, theta, height=None, correlation=None):
    total = 0.0
    for r in range(1, roots + 1):
        h, d = divmod(r * r, m)
        angle = j * d / m + theta * h
        first = (m - d) / m * cos(2 * pi * angle)
        second = d / m * cos(2 * pi * (angle + theta))
        if height is not None:
            first *= max(0.0, 1 - h / height)
            second *= max(0.0, 1 - (h + 1) / height)
        total += (first + second) * (correlation[d] if correlation is not None else 1.0)
    return total / roots


def verify_small_actual_graphs():
    comparisons = 0
    evaluations = 0
    for m, height, roots in ((4, 3, 3), (7, 4, 5), (9, 5, 6), (16, 3, 7)):
        vertices = [(a, u) for a in range(m) for u in range(height)]
        squares = {r * r for r in range(1, roots + 1)}
        j, theta = 2, 0.381
        target = carry_symbol(m, roots, j, theta, height)
        moments = [0.0] * m
        for a, u in vertices:
            for b, v in vertices:
                phases = 0
                weight = cos(2 * pi * (j * (b - a) / m + theta * (v - u)))
                for s in range(m):
                    x = m * u + (a + s) % m
                    y = m * v + (b + s) % m
                    if abs(x - y) in squares:
                        phases += 1
                        moments[s] += weight
                assert phases == averaged_pair_weight(m, a, u, b, v, squares)
                comparisons += m
        assert all(abs(moment / (2 * roots * len(vertices)) - target) < 1e-12 for moment in moments)
        evaluations += m
    return comparisons, evaluations


def verify_alias_series():
    count = 0
    for m in (9, 16, 25, 49):
        for j in (0, 1, m // 3, m // 2):
            for theta in (0.0, 0.18, -0.4):
                if theta == 0:
                    actual = fsum(cos(2 * pi * j * r * r / m) for r in range(1, m + 1)) / m
                else:
                    actual = fsum(
                        (sin(pi * (theta + k)) / (pi * (theta + k))) ** 2
                        * fsum(cos(2 * pi * (((j + theta + k) * r * r / m) % 1))
                               for r in range(1, m + 1)) / m
                        for k in range(-300, 301)
                    )
                assert abs(actual - carry_symbol(m, m, j, theta)) < 0.0007
                count += 1
    return count


def verify_negative_modes():
    full_row = []
    restricted = []
    for p in (7, 11, 13, 17, 23, 31, 43, 67, 101):
        m = p * p
        j = round(2 * m / 5)
        theta = 2 * m / 5 - j
        finite = carry_symbol(m, m, j, theta, height=64 * m)
        assert finite < -0.1
        full_row.append(finite)
        if p <= 43:
            labels = {a for a in range(m) if (3 * a + a // 7) % 5 not in (0, 1)}
            correlation = [
                sum((a + d) % m in labels for a in labels) / len(labels)
                for d in range(m)
            ]
            weighted = carry_symbol(m, m, j, theta, height=64 * m, correlation=correlation)
            assert weighted < -0.05
            restricted.append(weighted)
    return full_row, restricted


if __name__ == "__main__":
    comparisons, evaluations = verify_small_actual_graphs()
    print(f"{comparisons} physical pair/phase checks, {evaluations} finite quadratic evaluations")
    print(f"{verify_alias_series()} independent alias-series comparisons")
    full, restricted = verify_negative_modes()
    print(f"{len(full)} full-row checks, largest normalized quotient {max(full):.6f}")
    print(f"{len(restricted)} restricted-row checks, largest normalized quotient {max(restricted):.6f}")
