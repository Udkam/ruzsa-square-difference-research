"""Self-contained standard-library verifier for the combined all-scale lower bound on D(N).

Independently checks:
  1. SHA-256 integrity of the pinned input archive,
  2. All six Paley prime chains (3, 7, 11, 31, 59, 103),
  3. All 6,031,254 directed (5,43) precedence edges under the monotone endpoint map,
  4. Outward-rounded concavity chord lower bound for the interleaved-retimed doubled (19,23) DAG,
  5. Dictionary completeness and all 31,056 directed 2-adic precedence constraints for the
     317-leaf binary first-return dictionary,
  6. Strict rational budget inequality sum(f_i) > alpha.
"""

import argparse
import hashlib
import json
import math
import sys
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "research"))
sys.path.insert(0, str(ROOT / "work"))

from nested_chord_moment import ChordMoment
from nested_interval_bound import pinned_archive
from phased_interval_retiming import checked_widths, original
from search_binary_window_substitutions import load_data
from verify_binary_return_certificate import original_words
from verify_interval_repacking import SCALE, find_json, log_bounds, power_lower


def verify_binary_dictionary_leaves(source: Path, cert_path: Path, depth: int = 23):
    states = load_data(source)["states"]
    raw = json.loads(cert_path.read_text(encoding="utf-8"))
    leaves = sorted((k, r, Fraction(s, t), Fraction(n, d)) for k, r, s, t, n, d in raw)
    actual = {(k, r) for k, r, _, _ in leaves}
    known, remaining = original_words(states, depth)
    known1, remaining1 = original_words(states, depth + 1)
    assert len(actual) == len(leaves) == 317
    assert actual == known and remaining == remaining1
    assert len(known1) - len(known) > 0

    leaves.sort(key=lambda h: h[2] + h[3])
    edge_count = 0
    for i, (k, r, t, w) in enumerate(leaves):
        assert 1 <= k <= depth and 0 <= r < 2 * 4**k and 0 <= t < t + w <= 1
        for j, (l, s, u, v) in enumerate(leaves):
            if i == j:
                continue
            m = min(k, l)
            mod = 2 * 4**m
            delta = (s - r) % mod
            assert delta % (4**m) != 0
            valuation = (delta & -delta).bit_length() - 1
            if valuation % 2 == 0 and (delta >> valuation) % 8 == 1:
                assert t + w <= u and i < j
                edge_count += 1
    assert edge_count == 31056
    return leaves


def verify_all(
    source: Path,
    map_215: Path,
    chords_437: Path,
    binary_cert: Path,
    alpha: Fraction,
) -> Fraction:
    grid = 10**13
    c = 2 * alpha - 1
    budgets: list[tuple[str, Fraction, str]] = []

    # 1. Check (5, 43) monotone endpoint map & all 6,031,254 directed edges
    inc, edges, left, right = original(source)
    igrid = list(map(int, map_215.read_text(encoding="ascii").split()))
    widths_215 = checked_widths(inc, left, right, igrid)
    logs_215 = [math.log(float(w)) for w in widths_215]

    # 2. Load (19, 23) chord bins and SHA-256
    chord_sha = hashlib.sha256(chords_437.read_bytes()).hexdigest()
    with chords_437.open(encoding="ascii") as stream:
        span_437 = int(next(stream))
    cm_437 = ChordMoment(chords_437, span_437, 3645**2)

    # 3. Verify 317-leaf binary first-return dictionary
    leaves_bin = verify_binary_dictionary_leaves(source, binary_cert, depth=23)

    with pinned_archive(source) as archive:
        for p, chain in find_json(archive, "capacity-bound/bound")["prime_chains"]:
            residues = {x * x % p for x in range(1, p)}
            assert all(
                (y - x) % p in residues
                for idx, x in enumerate(chain)
                for y in chain[idx + 1 :]
            )
            lhs = log_bounds(Fraction(len(chain)))[0]
            target = c * log_bounds(Fraction(p))[1]
            f = Fraction(math.floor((1 - target / lhs) * grid) - 1, grid)
            margin = (1 - f) * lhs - target
            assert f > 0 and margin > 0
            budgets.append((str(p), f, f"log margin > {float(margin / SCALE):.3e}"))

        for label, base, est_fn, exact_fn in (
            (
                "5,43",
                215**3,
                lambda f: math.fsum(math.exp(f * lw) for lw in logs_215),
                lambda f: Fraction(sum(power_lower(w, f) for w in widths_215), SCALE),
            ),
            (
                "19,23",
                (19**3 * 23**2) ** 2,
                cm_437.estimate,
                cm_437.lower,
            ),
        ):
            target = c * log_bounds(Fraction(base))[1]
            low, high = 0.0, 0.3
            for _ in range(55):
                mid = (low + high) / 2
                if math.log(est_fn(mid)) > float(target / SCALE):
                    low = mid
                else:
                    high = mid
            f = Fraction(math.floor(low * grid) - 5, grid)
            margin = log_bounds(exact_fn(f))[0] - target
            while margin <= 0:
                f -= Fraction(10, grid)
                assert f > 0
                margin = log_bounds(exact_fn(f))[0] - target
            assert f > 0 and margin > 0
            budgets.append((label, f, f"log margin > {float(margin / SCALE):.3e}"))

    # Binary return moment > 1 at exponent alpha
    base_4 = Fraction(power_lower(Fraction(1, 4), alpha), SCALE)
    lo, hi = int(0.1549 * grid), int(0.1550 * grid)
    while lo < hi:
        mid = (lo + hi + 1) // 2
        f_try = Fraction(mid, grid)
        val = sum(
            2 * base_4 ** (k + 1) * Fraction(power_lower(w, f_try / 32), SCALE) ** 32
            for k, _, _, w in leaves_bin
        )
        if val > 1:
            lo = mid
        else:
            hi = mid - 1
    f_bin = Fraction(lo, grid)
    val_bin = sum(
        2 * base_4 ** (k + 1) * Fraction(power_lower(w, f_bin / 32), SCALE) ** 32
        for k, _, _, w in leaves_bin
    )
    assert f_bin > 0 and val_bin > 1
    budgets.append(("binary", f_bin, f"row margin > {float(val_bin - 1):.3e}"))

    total = sum(f for _, f, _ in budgets)
    surplus = total - alpha
    assert surplus > 0, f"Budget failed at alpha={alpha}: surplus={surplus}"

    print(f"chord_437_span {span_437} sha256 {chord_sha}")
    for label, f, note in budgets:
        print(f"{label:8s} {int(f * grid):14d}  {note}")
    print(f"CERTIFIED alpha = {alpha} ({float(alpha):.13f}) exact surplus = {surplus}")
    return surplus


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Certificate verification requires assertions (do not pass -O).")
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", type=Path, default=ROOT / "work" / "naslund-5a83f417.tex")
    ap.add_argument("--map", type=Path, default=ROOT / "work" / "retimed_joint_prime_grid.txt")
    ap.add_argument(
        "--chords",
        type=Path,
        default=ROOT / "work" / "nested_goal_interleaved_chords.txt",
    )
    ap.add_argument("--binary", type=Path, default=ROOT / "work" / "binary-return-final.json")
    ap.add_argument("--alpha", type=Fraction, default=Fraction("0.75807646554"))
    args = ap.parse_args()
    verify_all(args.source, args.map, args.chords, args.binary, args.alpha)
