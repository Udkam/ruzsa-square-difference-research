"""Integer certificate for the positive 2-adic-square-free {0,3}-word bound.

The states are (48,i), i=0,...,48, followed by (i,48), i=0,...,47.
All pairs of rank-order cutpoints are checked by outward rounding.
"""

from fractions import Fraction


GRID = 48
SCALE = 10**7
WEIGHTS = (
    673371, 673371, 673371, 673371, 673371, 673371, 673371, 673371,
    681790, 693756, 705677, 717016, 727827, 738183, 748143, 757896,
    767507, 776805, 785883, 794900, 803664, 812195, 820514, 828667,
    836790, 844732, 852505, 860122, 867591, 874922, 882124, 889204,
    896283, 903265, 910228, 917134, 923988, 930737, 937388, 943944,
    950410, 956790, 963088, 969306, 975567, 981786, 987929, 994000,
    1000000,
    673371, 747084, 774856, 797937, 815854, 830514, 844159, 856413,
    867055, 877311, 886240, 895844, 902701, 912252, 918450, 922336,
    927470, 934966, 941165, 946580, 949650, 953268, 958289, 962450,
    963110, 968598, 972245, 975024, 976234, 980238, 984032, 986941,
    989233, 990566, 993406, 997008, 998978, 998978, 1000000, 1000000,
    1000000, 1000000, 1000000, 1000000, 1000000, 1000000, 1000000, 1000000,
)


def upper_power(m):
    """Ceiling of SCALE*(m/(2*GRID))**(4/7), computed without real arithmetic."""
    target = SCALE**7*m**4
    denominator = (2*GRID)**4
    lo, hi = 0, SCALE
    while lo < hi:
        mid = (lo+hi)//2
        if mid**7*denominator >= target:
            hi = mid
        else:
            lo = mid+1
    assert lo**7*denominator >= target
    assert lo == 0 or (lo-1)**7*denominator < target
    return lo


def verify():
    states = [(GRID, i) for i in range(GRID+1)] + [(i, GRID) for i in range(GRID)]
    assert len(states) == len(WEIGHTS) and min(WEIGHTS) > 0
    weight = dict(zip(states, WEIGHTS))
    powers = [upper_power(m) for m in range(GRID+1)]

    def contribution(c, d):
        m = max(c, d)
        if m == 0:
            return 0  # A singleton endpoint is covered by the proof's additive bound.
        state = ((GRID*c+m-1)//m, (GRID*d+m-1)//m)
        return powers[m]*weight[state]

    scaled = {(c, d): contribution(c, d)
              for c in range(GRID+1) for d in range(GRID+1)}
    row_slacks = []
    worst_ratio = Fraction(0)
    for a, b in states:
        ceiling = SCALE*weight[a, b]
        max_value = max(
            scaled[min(a, x+1), min(a, y+1)] +
            scaled[max(0, b-x), max(0, b-y)]
            for x in range(GRID) for y in range(GRID)
        )
        assert max_value < ceiling, (a, b, max_value, ceiling)
        row_slacks.append(ceiling-max_value)
        worst_ratio = max(worst_ratio, Fraction(max_value, ceiling))
    assert min(row_slacks) == 4209000000
    print(f"states={len(states)} cut_cells={len(states)*GRID**2} exponent=4/7")
    print(f"min_integer_slack={min(row_slacks)} max_row_ratio={worst_ratio}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O or -OO to keep certificate assertions.")
    verify()
