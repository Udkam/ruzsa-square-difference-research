"""Verify interval repacking for sets avoiding square differences (Python 3.10+).

Pass the author's self-contained .tex file for offline verification. Without
an argument the checker retrieves it. Only pinned JSON data are read from
the embedded archive. No part of that archive is executed or extracted.
"""

import argparse
import base64
import hashlib
import io
import json
import re
import urllib.request
import zipfile
from bisect import insort
from collections import defaultdict
from fractions import Fraction
from functools import cache
from pathlib import Path


SOURCE = (
    "https://raw.githubusercontent.com/enaslund/sarkozy-lower-bound-0.758/"
    "5a83f4174578c242ff3ea9373c2d4b9e406a9ffb/"
    "papers/square-difference-free-sets-of-exponent-0.7580758318.tex"
)
ARCHIVE_HASH = "088f7876b76fd83745932beec88548df796ac02a2c3b66907608c79b721a8295"
ALPHA = Fraction("0.758075831858")
SCALE = 1 << 160
POWERS = {key: Fraction(value) for key, value in {
    3: "0.18191896832526", 7: "0.08576959202372",
    11: "0.10720430726427", 31: "0.08913666459110",
    59: "0.04214263883401", 103: "0.00236548889983",
    215: "0.02649832380152", 437: "0.06811505925836",
    2: "0.15492478891693",
}.items()}


def ceil_div(a, b):
    return -(-a // b)


def unit_log(a, b):
    """Outward integer bounds for SCALE * log(a/b), 1 <= a/b <= 2."""
    lo = (a - b) * SCALE // (a + b)
    hi = ceil_div((a - b) * SCALE, a + b)
    step_lo = lo * lo // SCALE
    step_hi = ceil_div(hi * hi, SCALE)
    acc_lo = acc_hi = 0
    for j in range(40):
        acc_lo += lo // (2 * j + 1)
        acc_hi += ceil_div(hi, 2 * j + 1)
        lo = lo * step_lo // SCALE
        hi = ceil_div(hi * step_hi, SCALE)
    tail = ceil_div(2 * hi * SCALE, 81 * (SCALE - step_hi))
    return 2 * acc_lo, 2 * acc_hi + tail


LOG2 = unit_log(2, 1)


@cache
def log_bounds(x):
    assert x > 0
    a, b = x.numerator, x.denominator
    k = a.bit_length() - b.bit_length()
    a <<= max(-k, 0)
    b <<= max(k, 0)
    if a < b:
        a *= 2
        k -= 1
    lo, hi = unit_log(a, b)
    if k >= 0:
        return lo + k * LOG2[0], hi + k * LOG2[1]
    return lo + k * LOG2[1], hi + k * LOG2[0]


@cache
def power_lower(x, f):
    """Return a lower bound for SCALE*x**f with 0 < x <= 1."""
    assert 0 < x <= 1 and f >= 0
    z = ceil_div(-log_bounds(x)[0] * f.numerator, f.denominator)
    assert 0 <= z <= 2 * SCALE
    lo = hi = SCALE
    for k in range(45, 0, -1):
        lo, hi = SCALE - ceil_div(z * hi, SCALE * k), SCALE - z * lo // (SCALE * k)
    # Taylor's remainder makes the odd degree polynomial a lower bound.
    return lo


@cache
def power_upper(x, f):
    """Rational upper endpoint for 0 < x <= 1 and 0 <= f <= 1."""
    assert 0 < x <= 1 and 0 <= f <= 1
    lower = Fraction(power_lower(x, (1-f)/16), SCALE)
    assert lower > 0
    return x / lower**16


def find_json(archive, fragment):
    names = [n for n in archive.namelist() if fragment in n and n.endswith(".json")]
    assert len(names) == 1
    return json.loads(archive.read(names[0]))


def incoming(points, primes, sign):
    """Predecessor masks from equality or the first differing base-p digit."""
    size = len(points)
    masks = [(1 << size) - 1] * size
    for axis, p in enumerate(primes):
        words = [tuple(point[axis]) for point in points]
        prefixes = defaultdict(int)
        for i, word in enumerate(words):
            for j in range(1, len(word) + 1):
                prefixes[word[:j]] |= 1 << i
        residues = {sign * t * t % p for t in range(1, p)}
        grouped = {}
        for word in set(words):
            mask = prefixes[word]
            for j, digit in enumerate(word):
                for r in residues:
                    mask |= prefixes.get(word[:j] + ((digit - r) % p,), 0)
            grouped[word] = mask
        for i, word in enumerate(words):
            masks[i] &= grouped[word]
    for i in range(size):
        masks[i] ^= 1 << i
        assert masks[i] >> i == 0
    return masks


def earliest(masks, widths):
    """Compute maximum weighted predecessor paths in topological order."""
    ends = []
    starts = []
    for i, (mask, w) in enumerate(zip(masks, widths)):
        start = next((v for v, bit in reversed(ends) if mask & bit), 0)
        starts.append(start)
        insort(ends, (start + w, 1 << i))
    return starts


def repack(data):
    pts, ps = data["points"], data["primes"]
    widths = data["width_numerators"]
    inc = incoming(pts, ps, 1)
    rev = incoming(pts[::-1], ps, -1)
    assert sum(x.bit_count() for x in inc) == {5: 6031254, 19: 2702580}[ps[0]]
    for step in range(4):
        left = earliest(inc, widths)
        right = earliest(rev, widths[::-1])[::-1]
        length = max(l + w for l, w in zip(left, widths))
        if step == 0:
            assert length == {5: 99999974386028, 19: 9999999218567850}[ps[0]]
        starts = [(l + length - r - w) // 2 for l, r, w in zip(left, right, widths)]
        ends = [length] * len(pts)
        pending = (1 << len(pts)) - 1
        for j in sorted(range(len(pts)), key=starts.__getitem__):
            predecessors = inc[j] & pending
            pending ^= predecessors
            while predecessors:
                bit = predecessors & -predecessors
                ends[bit.bit_length() - 1] = starts[j]
                predecessors ^= bit
        new = [e - s for e, s in zip(ends, starts)]
        assert all(v >= u > 0 for u, v in zip(widths, new))
        widths = new
    assert max(widths) < length
    # Check the final schedule directly in a different order from the update.
    by_end = sorted(range(len(pts)), key=ends.__getitem__)
    cursor = 0
    unfinished = (1 << len(pts)) - 1
    for j in sorted(range(len(pts)), key=starts.__getitem__):
        while cursor < len(pts) and ends[by_end[cursor]] <= starts[j]:
            unfinished ^= 1 << by_end[cursor]
            cursor += 1
        assert inc[j] & unfinished == 0
    return [Fraction(w, length) for w in widths]


def odd_parameter(data, base, f):
    widths = repack(data)
    total = Fraction(sum(power_lower(w, f) for w in widths), SCALE)
    margin = log_bounds(total)[0] - (2 * ALPHA - 1) * log_bounds(Fraction(base))[1]
    assert margin > 0
    return f, margin


def binary_vector(data, f):
    rows = [[(b["child"], power_lower(Fraction(*b["scale"]), f)) for b in st["branches"]]
            for st in data["states"]]
    precision = 10**30
    nums = [int(Fraction(v) * precision) for v in data["vector"]]
    for _ in range(100):
        out = [sum(w * nums[j] for j, w in row) for row in rows]
        nums = [v * precision // out[data["root"]] for v in out]
    assert min(nums) > 0
    return rows, nums


def binary_parameter(data, f):
    rows, nums = binary_vector(data, f)
    lower_growth = min(Fraction(sum(w * nums[j] for j, w in row),
                                SCALE * nums[i]) for i, row in enumerate(rows))
    margin = log_bounds(lower_growth)[0] - ALPHA * log_bounds(Fraction(4))[1]
    assert margin > 0
    return f, margin


def terminal_upper(state, f):
    """Bound every ordered mod-4 interval alphabet in the parity windows."""
    a, b, c, d, q = state["windows"]
    intervals = [(Fraction(l, q), Fraction(h, q)) for l, h in [(a, b), (c, d)] if l >= 0]
    lengths = [h-l for l, h in intervals]
    upper = 2 * power_upper(max(lengths), f)
    if len(intervals) == 2:
        overlap = min(h for _, h in intervals) - max(l for l, _ in intervals)
        if overlap > 0:
            for length in lengths:
                middle = min(overlap, length / 3)
                upper = max(upper, power_upper(middle, f)
                            + 2*power_upper((length-middle)/2, f))
    return upper


def fixed_policy_ceiling(data, gamma=Fraction("0.758075831858023")):
    """Bound the old root at every depth with any valid mod-4 leaf alphabet."""
    f = POWERS[2]
    _, nums = binary_vector(data, f)
    assert min(nums) * 2 > nums[data["root"]]
    ratios = []
    for i, state in enumerate(data["states"]):
        row = 0
        for branch in state["branches"]:
            width = Fraction(*branch["scale"])
            row += power_upper(width, f) * nums[branch["child"]]
        ratios.append(row / nums[i])
        ratios.append(terminal_upper(state, f) * nums[data["root"]] / nums[i])
    # Round the largest row ratio upwards strictly, to a short decimal.
    places = 10**16
    growth = Fraction(int(max(ratios) * places) + 1, places)
    assert max(ratios) < growth
    assert 2 < growth
    assert log_bounds(growth)[1] < gamma * log_bounds(Fraction(4))[0]
    return gamma, growth


def verify(archive):
    params = []

    def save(name, f, margin):
        assert f > 0 and margin > 0
        params.append(f)
        print(f"{name:12} f = {float(f):.14f}   log margin > {int(margin * 10**16 / SCALE)}e-16")

    bound = find_json(archive, "capacity-bound/bound")
    for p, chain in bound["prime_chains"]:
        t = len(chain)
        residues = {x*x % p for x in range(1, p)}
        assert all((b-a) % p in residues for i, a in enumerate(chain) for b in chain[i+1:])
        f = POWERS[p]
        margin = (1-f)*log_bounds(Fraction(t))[0] - (2*ALPHA-1)*log_bounds(Fraction(p))[1]
        save(f"chain {p}", f, margin)
    for q, base in [(215, 215**3), (437, 19**3*23**2)]:
        save(f"odd {q}", *odd_parameter(find_json(archive, f"/q{q}-"), base, POWERS[q]))
    binary = find_json(archive, "/binary-cert-")
    save("binary", *binary_parameter(binary, POWERS[2]))
    surplus = sum(params) - ALPHA
    assert surplus > 0
    print(f"alpha = {ALPHA}   exact surplus = {surplus}")
    gamma, growth = fixed_policy_ceiling(binary)
    print(f"fixed binary policy upper check: row multiplier < {growth}, gamma = {gamma}")


def main():
    if not __debug__:
        raise RuntimeError("Run without -O or -OO to enable the certificate checks.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", nargs="?", type=Path, help="author's self-contained .tex file")
    args = parser.parse_args()
    if args.source:
        text = args.source.read_text(encoding="utf-8")
    else:
        with urllib.request.urlopen(SOURCE, timeout=30) as response:
            text = response.read().decode("utf-8")
    match = re.search(r'PAYLOAD\s*=\s*"""(.*?)"""', text, re.DOTALL)
    assert match is not None
    payload = base64.b64decode("".join(match[1].split()), validate=True)
    assert hashlib.sha256(payload).hexdigest() == ARCHIVE_HASH
    with zipfile.ZipFile(io.BytesIO(payload)) as archive:
        verify(archive)


if __name__ == "__main__":
    main()
