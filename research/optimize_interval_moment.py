"""Improve the two fixed DAGs by transferring time between antichains.

A floating-point gradient proposes rational updates. The final lower bound
uses integer longest paths and outward rational powers. The pinned archive,
binary construction and the published repacking verifier are left untouched.
"""

import argparse
import base64
import hashlib
import heapq
import io
import math
import re
import sys
import zipfile
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

from interval_moment_dual import (
    DEFAULT_POWERS, coefficient, cover_edges, decimal_endpoint, maximum_antichain,
)
from verify_interval_repacking import (
    ALPHA, ARCHIVE_HASH, POWERS, SCALE, binary_parameter, ceil_div, earliest,
    find_json, incoming, log_bounds, power_lower, repack,
)


def starting_atoms(masks, widths):
    denominator = math.lcm(*(w.denominator for w in widths))
    nums = [int(denominator * w) for w in widths]
    starts = earliest(masks, nums)
    events = defaultdict(list)
    for i, (s, w) in enumerate(zip(starts, nums)):
        events[s].append(i)
        events[s + w].append(i)
    assert max(events) == denominator
    active = set()
    atoms = defaultdict(int)
    prev = 0
    for t, changes in sorted(events.items()):
        if t > prev:
            atoms[tuple(sorted(active))] += t-prev
        active.symmetric_difference_update(changes)
        prev = t
    assert not active
    return denominator, nums, atoms


def improve(rows, mass, nums, den, f, iterations):
    """Pairwise conditional gradients on the current antichain simplex."""
    gamma = float(f) - 1
    atom_sets = [set(row) for row in rows]
    incidence = [[] for _ in nums]
    for j, row in enumerate(rows):
        for i in row:
            incidence[i].append(j)
    grad = [(v/den)**gamma for v in nums]
    scores = [sum(grad[i] for i in row) for row in rows]
    cheap = [(s, j) for j, s in enumerate(scores) if mass[j]]
    costly = [(-s, j) for j, s in enumerate(scores)]
    heapq.heapify(cheap)
    heapq.heapify(costly)
    for iteration in range(iterations):
        while cheap and (cheap[0][0] != scores[cheap[0][1]] or mass[cheap[0][1]] == 0):
            heapq.heappop(cheap)
        while costly and -costly[0][0] != scores[costly[0][1]]:
            heapq.heappop(costly)
        low, source = cheap[0]
        neg_high, target = costly[0]
        difference = -neg_high-low
        if difference <= 1e-8:
            return iteration
        plus = sorted(atom_sets[target] - atom_sets[source])
        minus = sorted(atom_sets[source] - atom_sets[target])
        limit = min([mass[source]] + [nums[i] - 1 for i in minus])
        if limit <= 0:
            return iteration

        def slope(step):
            return (sum(((nums[i] + step)/den)**gamma for i in plus) -
                    sum(((nums[i] - step)/den)**gamma for i in minus))

        if slope(limit) >= 0:
            step = limit
        else:
            curvature = -gamma * (sum(grad[i] / nums[i] for i in plus)
                                  + sum(grad[i] / nums[i] for i in minus))
            step = max(1, min(limit, int(difference / curvature)))
            while step > 1 and slope(step) < -0.05*difference:
                step //= 2
        mass[source] -= step
        mass[target] += step
        changed = {source, target}
        for i in plus:
            nums[i] += step
            grad[i] = (nums[i]/den)**gamma
            changed.update(incidence[i])
        for i in minus:
            nums[i] -= step
            grad[i] = (nums[i]/den)**gamma
            changed.update(incidence[i])
        for j in sorted(changed):
            scores[j] = sum(grad[i] for i in rows[j])
            if mass[j]:
                heapq.heappush(cheap, (scores[j], j))
            heapq.heappush(costly, (-scores[j], j))
        if (iteration + 1) % 2000 == 0:
            cheap = [(s, j) for j, s in enumerate(scores) if mass[j]]
            costly = [(-s, j) for j, s in enumerate(scores)]
            heapq.heapify(cheap)
            heapq.heapify(costly)
    return iterations


def wide_power_upper(x, f):
    """Outward upper bound for SCALE*x**f, using x / x**(1-f)."""
    root = power_lower(x, (1-f)/16)
    assert root > 0
    return ceil_div(x.numerator * SCALE**17, x.denominator * root**16)


def certify_weighted_widths(masks, den, nums, f):
    starts = earliest(masks, nums)
    assert min(nums) > 0 and max(s + n for s, n in zip(starts, nums)) <= den
    return Fraction(sum(power_lower(Fraction(n, den), f) for n in nums), SCALE)


def run(data, q, f, rounds, steps):
    masks = incoming(data["points"], data["primes"], 1)
    covers, ancestors = cover_edges(masks)
    widths = repack(data)
    den, nums, atoms = starting_atoms(masks, widths)
    rows = list(atoms)
    mass = [atoms[a] for a in rows]
    known = set(atoms)
    initial_upper = Fraction(sum(wide_power_upper(w, f) for w in widths), SCALE)
    initial_lower = certify_weighted_widths(masks, den, nums, f)
    print(f"q={q} vertices={len(nums)} f={f} support={len(rows)}", flush=True)
    last_upper = None
    for n in range(rounds + 1):
        w = [Fraction(v, den) for v in nums]
        cap = 10**9
        weights = [coefficient(v, f, cap) for v in w]
        flow, antichain = maximum_antichain(weights, covers, ancestors)
        optimum = sum(weights)-flow
        upper = ((1-f)*sum(a*v for a, v in zip(weights, w)) + f*optimum)/cap
        if last_upper is None or upper < last_upper:
            last_upper = upper
        lower = certify_weighted_widths(masks, den, nums, f)
        gain = (lower-initial_upper) / initial_upper
        error = (last_upper-lower) / lower
        assert lower <= last_upper and initial_lower <= initial_upper
        if n > 0:
            assert gain > 0
        print(f"  round={n} lower={decimal_endpoint(lower, 15, upper=False)} "
              f"upper={decimal_endpoint(last_upper, 15, upper=True)} "
              f"relative_gain_lower={decimal_endpoint(max(gain, 0), 15, upper=False)} "
              f"gap<={decimal_endpoint(error, 15, upper=True)}", flush=True)
        if n == rounds:
            break
        row = tuple(antichain)
        if row not in known:
            rows.append(row)
            mass.append(0)
            known.add(row)
        improve(rows, mass, nums, den, f, steps)
    # Independently reconstruct the width vector from the antichain mixture.
    check = [0]*len(nums)
    assert min(mass) >= 0 and sum(mass) == den
    for row, ticks in zip(rows, mass):
        row_mask = sum(1 << i for i in row)
        assert all(ancestors[i] & row_mask == 0 for i in row)
        for i in row:
            check[i] += ticks
    assert check == nums
    return [Fraction(v, den) for v in nums]


def verify_exponent(archive, widths, alpha):
    """Check all nine component moments and the final exact power budget."""
    powers = []
    grid = 10**14

    def accept(label, f, margin):
        assert f > 0 and margin > 0, (label, f, margin)
        powers.append(f)
        print(f"  {label} f={f} log_margin_lower={decimal_endpoint(margin/SCALE, 16, upper=False)}")

    bound = find_json(archive, "capacity-bound/bound")
    for p, chain in bound["prime_chains"]:
        s = len(chain)
        residues = {i*i % p for i in range(1, p)}
        assert all((b-a) % p in residues for j, a in enumerate(chain) for b in chain[j+1:])
        # Use the endpoint arithmetic itself to propose a strict grid value.
        log_s = log_bounds(Fraction(s))[0]
        goal = (2*alpha-1)*log_bounds(Fraction(p))[1]
        f = Fraction(math.floor((1-goal/log_s)*grid)-1, grid)
        accept(f"chain {p}", f, (1-f)*log_s-goal)

    for q, base in ((215, 215**3), (437, 19**3*23**2)):
        logs = [math.log(w) for w in widths[q]]
        target = float((2*alpha-1))*math.log(base)
        lo, hi = 0.0, 1.0
        for _ in range(50):
            mid = (lo+hi)/2
            if math.log(math.fsum(math.exp(mid*x) for x in logs)) > target:
                lo = mid
            else:
                hi = mid
        f = Fraction(math.floor(lo*grid)-4, grid)
        total = Fraction(sum(power_lower(w, f) for w in widths[q]), SCALE)
        accept(f"odd {q}", f, log_bounds(total)[0] - (2*alpha-1)*log_bounds(Fraction(base))[1])

    binary = find_json(archive, "/binary-cert-")
    change = (alpha-ALPHA)*log_bounds(Fraction(4))[1]
    # The original routine returns a certified margin at ALPHA. Subtract the
    # full target change, retaining the same matrix and integer vector proof.
    lo, hi = 0, int(POWERS[2]*grid)
    while lo < hi:
        mid = (lo+hi+1)//2
        _, margin = binary_parameter(binary, Fraction(mid, grid))
        if margin > change:
            lo = mid
        else:
            hi = mid-1
    f = Fraction(lo, grid)
    _, margin = binary_parameter(binary, f)
    accept("binary", f, margin-change)
    surplus = sum(powers)-alpha
    assert surplus > 0, (alpha, surplus)
    print(f"  certified_alpha={alpha} surplus={surplus}")


def main():
    if not __debug__:
        raise RuntimeError("Run without -O or -OO to keep all certificate checks.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("--q", type=int, nargs="+", choices=tuple(DEFAULT_POWERS), default=[215, 437])
    parser.add_argument("--rounds", type=int, default=4)
    parser.add_argument("--steps", type=int, default=8000)
    parser.add_argument("--alpha", type=Fraction, help="verify an improved nine-component exponent")
    args = parser.parse_args()
    if args.rounds < 0 or args.steps < 1:
        parser.error("rounds must be nonnegative and steps positive")
    if args.alpha is not None and (args.alpha <= ALPHA or set(args.q) != set(DEFAULT_POWERS)):
        parser.error("an improved exponent needs both DAGs and alpha above the original target")
    src = args.source.read_text(encoding="utf-8")
    match = re.search(r'PAYLOAD\s*=\s*"""(.*?)"""', src, re.DOTALL)
    assert match is not None
    raw = base64.b64decode("".join(match[1].split()), validate=True)
    assert hashlib.sha256(raw).hexdigest() == ARCHIVE_HASH
    with zipfile.ZipFile(io.BytesIO(raw)) as archive:
        widths = {}
        for q in args.q:
            data = find_json(archive, f"/q{q}-")
            sys.setrecursionlimit(max(sys.getrecursionlimit(), 2*len(data["points"])+10))
            widths[q] = run(data, q, DEFAULT_POWERS[q], args.rounds, args.steps)
        if args.alpha is not None:
            verify_exponent(archive, widths, args.alpha)


if __name__ == "__main__":
    main()
