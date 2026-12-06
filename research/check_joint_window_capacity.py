"""Certify the sharp densities for length-five windows with two or three square steps."""

from fractions import Fraction


def verify_period(modulus, residues, forbidden):
    differences = {(x - y) % modulus for x in residues for y in residues}
    assert all(d % modulus not in differences for d in forbidden)
    return differences


def maximum_prefix_counts(length, forbidden):
    """maxima[n] is the optimum on [0,n) for the given set of positive distances."""
    width = max(forbidden)
    block_append = sum(1 << (distance - 1) for distance in forbidden)
    suffix_mask = (1 << width) - 1
    states = {0: 0}
    maxima = [0]
    for _ in range(length):
        following = {}
        for suffix, count in states.items():
            empty_last = (suffix << 1) & suffix_mask
            following[empty_last] = max(count, following.get(empty_last, -1))
            if not suffix & block_append:
                occupied_last = empty_last | 1
                following[occupied_last] = max(count + 1, following.get(occupied_last, -1))
        states = following
        maxima.append(max(states.values()))
    return maxima, len(states)


def main():
    two_step_diffs = verify_period(13, {0, 2, 5, 7, 10}, (1, 4, 25, 100))
    assert 16 % 13 in two_step_diffs
    residues = {0, 2, 5, 8, 11, 14, 17, 20, 23}
    differences = verify_period(26, residues, (1, 4, 16, 25, 100))
    fitting_roots = [
        s for s in range(26)
        if (s * s) % 26 not in differences and (4 * s * s) % 26 not in differences
    ]
    assert fitting_roots == [1, 2, 5, 10, 16, 21, 24, 25]
    # Dropping 100 yields an upper bound for the full model.
    bound, states = maximum_prefix_counts(104, (1, 4, 16, 25))
    assert states == 21508
    assert (bound[25], bound[52], bound[78], bound[103], bound[104]) == (10, 19, 28, 36, 36)
    assert Fraction(bound[104], 104) == Fraction(len(residues), 26)
    prefix_excess = max(Fraction(numerator) - Fraction(9 * n, 26)
                        for n, numerator in enumerate(bound[:-1]))
    print(f"maximum on 104 sites = {bound[104]}; legal suffixes = {states}")
    print(f"sharp density = 9/26; uniform additive upper error <= {prefix_excess}")
    print(f"compatible window-root residues modulo 26 = {fitting_roots}")


if __name__ == "__main__":
    main()
