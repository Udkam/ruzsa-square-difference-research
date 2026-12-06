"""Verify the ordered moments used to extract an unrestricted modular layer."""

import argparse
import sys
from fractions import Fraction
from itertools import combinations
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "research"))
from nested_interval_bound import Schedule, pinned_archive
from verify_interval_repacking import (
    SCALE, binary_vector, find_json, log_bounds, power_lower,
)

RHO = Fraction("0.751624")
NUMERATORS = {
    3: 2023707, 7: 1086251, 11: 1295239, 31: 1119080, 59: 660888,
    103: 273061, 47: 42813, 71: 236841, 215: 565657, 437: 1010435,
    2: 1686156,
}
POWERS = {p: Fraction(n, 10**7) for p, n in NUMERATORS.items()}


def margin(p, value):
    assert value > 0, (p, value)
    print(f"{p:3}   {NUMERATORS[p]:7}   {float(value / SCALE):.10e}")


def small_crt_check():
    # Each ordered chain controls the low digit, with one entirely free high digit.
    levels = {}
    for i, a in enumerate([0, 1]):
        for j, b in enumerate([0, 4, 1]):
            for x in range(a, 9, 3):
                for y in range(b, 49, 7):
                    v = x + 9 * ((y - x) * pow(9, -1, 49) % 49)
                    levels.setdefault(i + j, []).append(v)
    seen = {v for level in levels.values() for v in level}
    assert len(seen) == 126
    squares = {i * i % 441 for i in range(441)}
    for level in levels.values():
        assert all((a - b) % 441 not in squares and (b - a) % 441 not in squares
                   for a, b in combinations(level, 2))
    print("small CRT layers mod 441:", [len(v) for v in levels.values()])


def binary_geometry(data):
    windows = []
    for state in data["states"]:
        a, b, c, d, q = state["windows"]
        pair = [None if lo < 0 else (Fraction(lo, q), Fraction(hi, q))
                for lo, hi in [(a, b), (c, d)]]
        assert any(window is not None for window in pair)
        assert all(0 <= lo < hi <= 1 for lo, hi in filter(None, pair))
        windows.append(pair)
    assert windows[data["root"]] == [(0, 1), (0, 1)]
    for i, state in enumerate(data["states"]):
        placed = {}
        used = set()
        for branch in state["branches"]:
            r = branch["r"]
            assert 0 <= r <= 3 and r not in used
            used.add(r)
            scale, shift = (Fraction(*branch[k]) for k in ("scale", "shift"))
            assert scale > 0 and branch["reflect"] in (0, 1) and branch["swap"] in (0, 1)
            for parity, window in enumerate(windows[branch["child"]]):
                if window is None:
                    continue
                lo, hi = window
                if branch["reflect"]:
                    lo, hi = 1 - hi, 1 - lo
                lo, hi = shift + scale * lo, shift + scale * hi
                dest = windows[i][r % 2]
                assert dest is not None and dest[0] <= lo < hi <= dest[1]
                placed[r + 4 * (parity ^ branch["swap"])] = (lo, hi)
        for k, (_, hi) in placed.items():
            if (k + 1) % 8 in placed:
                assert hi <= placed[(k + 1) % 8][0]


def check(source):
    def log_upper(n):
        return log_bounds(Fraction(n))[1]

    normalized = 2 * RHO - 1
    print("component, numerator over 10^7, certified log margin (rounded display)")
    with pinned_archive(source) as archive:
        chains = list(find_json(archive, "capacity-bound/bound")["prime_chains"])
        chains.extend([(47, [0, 1, 3, 9, 37, 17, 4]),
                       (71, [0, 8, 12, 18, 48, 27, 1, 37, 20])])
        assert {p for p, _ in chains} == set(POWERS) - {215, 437, 2}
        for p, chain in chains:
            squares = {i * i % p for i in range(1, p)}
            assert p % 4 == 3
            assert all((b - a) % p in squares for a, b in combinations(chain, 2))
            value = (1 - POWERS[p]) * log_bounds(Fraction(len(chain)))[0]
            margin(p, value - normalized * log_upper(p))

        for key, root in [(215, 215**3), (437, 19**3 * 23**2)]:
            data = find_json(archive, f"/q{key}-")
            layout = Schedule(data)
            den = data["width_denominator"]
            assert layout.L <= den and 0 < min(layout.widths) <= max(layout.widths) < den
            assert len(set(layout.points)) == len(layout.points)
            product = 1
            for axis, p in enumerate(layout.ps):
                k = len(layout.points[0][axis])
                assert all(len(x[axis]) == k and all(0 <= v < p for v in x[axis])
                           for x in layout.points)
                product *= p**k
            assert product == root
            lower = sum(power_lower(Fraction(w, den), POWERS[key] / 16)**16
                        // SCALE**15 for w in layout.widths)
            margin(key, log_bounds(Fraction(lower, SCALE))[0] - normalized * log_upper(root))

        data = find_json(archive, "/binary-cert-")
        binary_geometry(data)
        rows, v = binary_vector(data, POWERS[2])
        factor = min(Fraction(sum(w * v[j] for j, w in row), SCALE * v[i])
                     for i, row in enumerate(rows))
        margin(2, log_bounds(factor)[0] - RHO * log_upper(4))
    total = sum(NUMERATORS.values())
    assert total > 10**7
    print("sum of powers:", f"{total}/10000000")
    print("gap exponent at gamma=0.758076425:",
          float((1 - Fraction("0.758076425")) / (RHO + 1 - Fraction("0.758076425"))))
    small_crt_check()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, nargs="?",
                        default=ROOT / "work" / "naslund-5a83f417.tex")
    check(parser.parse_args().source)
