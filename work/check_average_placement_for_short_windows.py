from math import isqrt


def fibres(points, modulus):
    result = {}
    for point in points:
        quotient, residue = divmod(point, modulus)
        result.setdefault(residue, []).append(quotient)
    return result


def quotient_edges(quotients, placement, half_window):
    return sum(
        isqrt(placement + y - x + half_window)
        - isqrt(placement + y - x - half_window - 1)
        for group in quotients.values()
        for x in group
        for y in group
    )


def physical_edges(points, q, placement, half_window):
    modulus = q * q
    centre = modulus * placement
    radius = modulus * half_window
    return sum(
        isqrt(centre + y - x + radius) // q
        - isqrt(centre + y - x - radius - 1) // q
        for x in points
        for y in points
        if (y - x) % modulus == 0
    )


def check_exact_host():
    # This exact fixture for D(95)=23 is also verified by the existing cycle checker.
    host = (2, 5, 7, 10, 12, 15, 22, 29, 36, 42, 49, 55, 57, 60, 63,
            68, 70, 75, 81, 87, 89, 92, 94)
    placements = incidences = 0
    for q, root, half_window in ((1, 46, 4), (2, 20, 5)):
        groups = fibres(host, q * q)
        for placement in range(root * root, 2 * root * root + 1):
            quotient_count = quotient_edges(groups, placement, half_window)
            assert quotient_count == physical_edges(host, q, placement, half_window)
            incidences += quotient_count
            placements += 1
    return placements, incidences


def check_tangent_selection():
    digits = (0, 2, 5, 7, 10, 12, 15, 17, 20, 22)
    points = tuple(x + 25 * y + 625 * z for x in digits for y in digits for z in digits)
    q, root, half_window = 5, 401, 8
    modulus, period = q * q, 2 * root
    placement = root * root + root
    groups = fibres(points, modulus)
    quotient_width = (25 ** 3 + modulus - 1) // modulus
    gap_radius = quotient_width - 1 + half_window
    root_margin = max(
        root - isqrt(placement - gap_radius),
        isqrt(placement + gap_radius) - root,
    )
    margin = root_margin * root_margin + half_window + 1
    window = root - margin
    kept = []
    for residue, group in groups.items():
        start = max(range(period), key=lambda s: sum((x - s) % period < window for x in group))
        chosen = [x for x in group if (x - start) % period < window]
        assert len(chosen) * period >= len(group) * window
        kept.extend(modulus * x + residue for x in chosen)
    assert physical_edges(points, q, placement, half_window) > 0
    assert quotient_edges(fibres(kept, modulus), placement, half_window) == 0
    assert physical_edges(kept, q, placement, half_window) == 0
    return len(points), len(kept), len(groups), physical_edges(points, q, placement, half_window)


if __name__ == "__main__":
    print("placements, incidences:", check_exact_host())
    print("original, kept, occupied fibres, original incidences:", check_tangent_selection())
