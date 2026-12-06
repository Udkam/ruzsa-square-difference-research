"""Exact finite checks for tilted true capacities and their window caps."""

from fractions import Fraction

from check_square_window_capped_capacity import (
    independent_sets,
    largest_independent_set,
    square_windows_fit,
)


def root_ceiling(value, power):
    candidate = 1
    while candidate ** power < value:
        candidate += 1
    return candidate


def check_profile(true, witnesses, prefix, transition, tilt_tenths, penalty_tenths):
    width = len(true) - 1
    size_power = [Fraction(0)]
    sample_power = [Fraction(0)]
    caps = [0]
    for length in range(1, width + 1):
        penalty_power = max(Fraction(1), Fraction(length, transition)) ** penalty_tenths
        sample_power.append(1 / (length ** tilt_tenths * penalty_power))
        size_power.append(true[length] ** 10 * sample_power[length])
        caps.append(max(caps[-1], true[prefix], root_ceiling(size_power[length], 10)))

    checked_scales = 0
    amplification_tenths = 7
    constant_power = min(
        Fraction(true[n], true[m]) ** 10 * Fraction(m, n) ** amplification_tenths
        for n in range(1, width + 1)
        for m in range(1, n + 1)
    )
    total_tilt_tenths = tilt_tenths + penalty_tenths
    rate_tenths = amplification_tenths - total_tilt_tenths
    assert rate_tenths > 0
    for width_to_sample in range(1, width + 1):
        for length in range(1, width_to_sample + 1):
            expected_power = sample_power[width_to_sample] * true[length] ** 10
            assert expected_power <= size_power[length] * Fraction(
                length, width_to_sample
            ) ** tilt_tenths
            checked_scales += 1
        maximizing_width = max(range(1, width_to_sample + 1), key=size_power.__getitem__)
        assert Fraction(maximizing_width, width_to_sample) ** rate_tenths >= constant_power
        assert (
            size_power[maximizing_width] / size_power[width_to_sample]
        ) ** rate_tenths <= constant_power ** -total_tilt_tenths

    kept = [square_windows_fit(points, caps.__getitem__) for points in witnesses]
    capacity = [0] * (width + 1)
    for points, valid in zip(witnesses, kept):
        if valid and points:
            stop = points[-1] + 1
            capacity[stop] = max(capacity[stop], len(points))
    for stop in range(1, width + 1):
        capacity[stop] = max(capacity[stop], capacity[stop - 1])
    assert capacity[:prefix + 1] == true[:prefix + 1]
    assert all(
        square_windows_fit(points, capacity.__getitem__) == valid
        for points, valid in zip(witnesses, kept)
    )
    return checked_scales, capacity[width]


def main():
    width = 24
    oracle = largest_independent_set(width)
    true = [oracle((1 << n) - 1).bit_count() for n in range(width + 1)]
    witnesses = list(independent_sets(width))
    checked_scales = 0
    final_sizes = []
    for prefix, transition, tilt, penalty in ((4, 6, 1, 2), (6, 7, 2, 1), (9, 10, 3, 2)):
        new_checks, final_size = check_profile(true, witnesses, prefix, transition, tilt, penalty)
        checked_scales += new_checks
        final_sizes.append(final_size)
    print(f"{checked_scales} exact expected-size comparisons and {3 * len(witnesses)} cap checks")
    print(f"At width {width}, true capacity {true[width]}, tilted-cap capacities {final_sizes}")


if __name__ == "__main__":
    main()
