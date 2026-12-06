"""Enumerate exact peak-valley covering costs for all extremizers at small widths."""

from collections import Counter
from functools import cache
from math import isqrt
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "research"))
from square_block_experiment import extremizers
from check_peak_valley_covers import D, ceildiv, fractional_cover


@cache
def windows(x, u):
    max_width = isqrt(x * x // u)
    result = []
    for q in range(1, isqrt(x - 1) + 2):
        step = q * q
        for w in range(1, min(max_width, 1 + (x - 1) // step) + 1):
            if q > 1 and w == 1:
                continue
            price = D(ceildiv(u * w, x))
            for a in range(x - step * (w - 1)):
                result.append(((a, step, w), price, sum(1 << (a + t * step) for t in range(w))))
    return result


def optimum(x, u, points):
    physical = sum(1 << a for a in points)
    unique, reps = {}, {}
    for window, cost, covered in windows(x, u):
        hit = physical & covered
        if hit and (hit not in unique or unique[hit] > cost):
            unique[hit], reps[hit] = cost, window
    indices = {hit: sum(1 << i for i, a in enumerate(points) if hit >> a & 1)
               for hit in unique}
    value, dual, cover = fractional_cover(points, {indices[h]: c for h, c in unique.items()})
    rep = {indices[h]: win for h, win in reps.items()}
    certificate = [(rep[h], str(weight)) for h, weight in cover.items()]
    return value, [str(dual.get(i, 0)) for i in range(len(points))], certificate


def scan(limit):
    first = {}
    checked = 0
    for x in range(2, limit + 1):
        sets = extremizers(x)
        assert all(len(a) == D(x) for a in sets)
        for u in range(1, x):
            results = [(a, *optimum(x, u, a)) for a in sets]
            checked += len(results)
            costs = Counter(row[1] for row in results)
            over = max(costs) > D(u)
            mixed = over and min(costs) <= D(u)
            noninteger = any(v > D(u) and v.denominator != 1 for v in costs)
            scopes = {"any": True, "D(U)>=2": D(u) >= 2,
                      "D(U)>=2, X>=2U": D(u) >= 2 and x >= 2 * u}
            flags = {"some": over, "all": min(costs) > D(u), "mixed": mixed,
                     "fractional excess": noninteger}
            for scope, included in scopes.items():
                for flag, passed in flags.items():
                    key = (scope, flag)
                    if included and passed and key not in first:
                        first[key] = (x, u, sorted((str(v), k) for v, k in costs.items()))
                        print("FIRST", key, first[key], flush=True)
                        selected = {min(costs), max(costs)} | {
                            min((v for v in costs if v > D(u) and v.denominator != 1),
                                default=max(costs))}
                        for target in sorted(selected):
                            print("  CERT", next(row for row in results if row[1] == target), flush=True)
    print("Exact extremizer/scale LPs:", checked)
    if limit >= 15:
        assert first[("any", "all")] == (3, 2, [("2", 1)])
        assert first[("any", "mixed")] == (5, 2, [("1", 3), ("2", 2)])
        assert first[("any", "fractional excess")] == (9, 2, [("2", 4), ("3/2", 1)])
        assert first[("D(U)>=2", "all")] == (6, 5, [("3", 2)])
        assert first[("D(U)>=2", "mixed")] == (7, 4, [("2", 4), ("3", 1)])
        assert first[("D(U)>=2, X>=2U", "all")] == (11, 4, [("3", 3)])
        expected = (15, 5, [("2", 9), ("3", 4), ("8/3", 1)])
        assert first[("D(U)>=2, X>=2U", "mixed")] == expected
        assert first[("D(U)>=2", "fractional excess")] == expected
    return first


if __name__ == "__main__":
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else 18
    scan(limit)

