"""Certify upper and lower bounds for the two fixed interval DAG moments.

Use the author's .tex attachment and the same pinned archive as the interval
repacking verifier. The default moment powers refer to alpha=0.758075831858.
Use --f215 and --f437 to examine different rational powers.
"""

import argparse
import base64
import hashlib
import io
import re
import sys
import zipfile
from collections import deque
from fractions import Fraction
from pathlib import Path

from verify_interval_repacking import (
    ARCHIVE_HASH, POWERS, SCALE, ceil_div, find_json, incoming, log_bounds, power_lower, repack,
)


DEFAULT_POWERS = {215: Fraction("0.02649832380152"), 437: Fraction("0.06811505925836")}


def cover_edges(incoming_masks):
    """Remove exactly those incoming arcs already implied by another path."""
    ancestors = []
    covers = []
    for vertex, candidates in enumerate(incoming_masks):
        assert candidates >> vertex == 0
        reachable = 0
        while candidates:
            pred = candidates.bit_length() - 1
            covers.append((pred, vertex))
            implied = ancestors[pred] | (1 << pred)
            reachable |= implied
            candidates &= ~implied
        ancestors.append(reachable)
    return covers, ancestors


class FlowNetwork:
    """Integral Dinic max flow, with explicit feasibility and cut checks."""

    def __init__(self, size):
        self.adj = [[] for _ in range(size)]
        self.to = []
        self.residual = []
        self.original = []

    def add(self, u, v, capacity):
        edge = len(self.to)
        self.adj[u].append(edge)
        self.adj[v].append(edge + 1)
        self.to.extend((v, u))
        self.residual.extend((capacity, 0))
        self.original.append(capacity)

    def solve(self, source, sink):
        size = len(self.adj)
        total = 0
        while True:
            level = [-1] * size
            level[source] = 0
            queue = deque([source])
            while queue:
                u = queue.popleft()
                for edge in self.adj[u]:
                    v = self.to[edge]
                    if self.residual[edge] and level[v] < 0:
                        level[v] = level[u] + 1
                        queue.append(v)
            if level[sink] < 0:
                break

            cursor = [0] * size

            def augment(u, budget):
                if u == sink:
                    return budget
                arcs = self.adj[u]
                while cursor[u] < len(arcs):
                    edge = arcs[cursor[u]]
                    v = self.to[edge]
                    cap = self.residual[edge]
                    if cap and level[v] == level[u] + 1:
                        sent = augment(v, min(cap, budget))
                        if sent:
                            self.residual[edge] -= sent
                            self.residual[edge ^ 1] += sent
                            return sent
                    cursor[u] += 1
                return 0

            budget = sum(self.residual[e] for e in self.adj[source])
            while (sent := augment(source, budget)):
                total += sent

        balance = [0] * size
        cut = 0
        for i, cap in enumerate(self.original):
            v, u = self.to[2*i:2*i+2]
            remaining, flow = self.residual[2*i:2*i+2]
            assert 0 <= flow <= cap and flow + remaining == cap
            balance[u] -= flow
            balance[v] += flow
            if level[u] >= 0 and level[v] < 0:
                cut += cap
        assert balance[source] == -total and balance[sink] == total == cut
        assert all(x == 0 for i, x in enumerate(balance) if i not in (source, sink))
        return total, level


def maximum_antichain(weights, covers, ancestors):
    n = len(weights)
    source, sink = 2*n, 2*n+1
    network = FlowNetwork(sink + 1)
    total = sum(weights)
    for i, w in enumerate(weights):
        network.add(source, i, w)
        network.add(n+i, sink, w)
    for i, j in covers:
        network.add(i, n+j, total + 1)
        network.add(n+i, n+j, total + 1)
    flow, cut = network.solve(source, sink)
    antichain = [i for i in range(n) if cut[i] >= 0 and cut[n+i] < 0]
    mask = sum(1 << i for i in antichain)
    assert all(ancestors[i] & mask == 0 for i in antichain)
    assert sum(weights[i] for i in antichain) == total - flow
    return flow, antichain


def coefficient(w, f, denominator):
    """Round an outward upper bound for denominator * w**(f-1)."""
    root = power_lower(w, (1-f) / 16)
    assert root > 0
    return ceil_div(denominator * SCALE**16, root**16)


def decimal_endpoint(x, places, *, upper):
    scale = 10**places
    shift = ceil_div if upper else int.__floordiv__
    integer = shift(x.numerator * scale, x.denominator)
    return f"{integer // scale}.{integer % scale:0{places}d}"


def verify_dag(data, q, f, digits):
    assert 0 < f < 1
    masks = incoming(data["points"], data["primes"], 1)
    covers, ancestors = cover_edges(masks)
    widths = repack(data)
    den = 10**digits
    weights = [coefficient(w, f, den) for w in widths]
    flow, antichain = maximum_antichain(weights, covers, ancestors)
    antichain_weight = sum(weights) - flow
    tangent_weights = sum(a*w for a, w in zip(weights, widths))
    upper = ((1-f)*tangent_weights + f*antichain_weight) / den
    lower = Fraction(sum(power_lower(w, f) for w in widths), SCALE)
    gap = (upper - lower) / lower
    assert gap >= 0
    print(f"q={q} f={f} vertices={len(widths)} covers={len(covers)} denominator={den}")
    print(f"  sum_a={sum(weights)} flow={flow} max_antichain_weight={antichain_weight} "
          f"antichain_size={len(antichain)}")
    print(f"  sum_a_times_w={tangent_weights}")
    print(f"  moment_lower={decimal_endpoint(lower, 15, upper=False)} "
          f"moment_upper={decimal_endpoint(upper, 15, upper=True)}")
    print(f"  relative_gap_upper={decimal_endpoint(gap, 15, upper=True)}")
    return upper


def check_odd_ceiling(archive, upper_moments, alpha):
    """Exclude the reference contributions at alpha for the eight odd components."""
    threshold = 2 * alpha - 1
    for q, modulus_root in ((215, 215**3), (437, 19**3 * 23**2)):
        margin = threshold * log_bounds(Fraction(modulus_root))[0] - log_bounds(upper_moments[q])[1]
        assert margin > 0
        print(f"  excluded odd {q}: log margin > {int(margin * 10**12 / SCALE)}e-12")
    for p, chain in find_json(archive, "capacity-bound/bound")["prime_chains"]:
        margin = threshold * log_bounds(Fraction(p))[0] - (1-POWERS[p])*log_bounds(Fraction(len(chain)))[1]
        assert margin > 0
        print(f"  excluded chain {p}: log margin > {int(margin * 10**12 / SCALE)}e-12")


def main():
    if not __debug__:
        raise RuntimeError("Run without -O or -OO to keep all certificate checks.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="author's self-contained .tex file")
    parser.add_argument("--digits", type=int, default=9, help="decimal capacity precision")
    for q, power in DEFAULT_POWERS.items():
        parser.add_argument(f"--f{q}", type=Fraction, default=power)
    args = parser.parse_args()
    if args.digits < 0 or not (0 < args.f215 < 1 and 0 < args.f437 < 1):
        parser.error("digits must be nonnegative and powers strictly between zero and one")
    match = re.search(r'PAYLOAD\s*=\s*"""(.*?)"""', args.source.read_text(encoding="utf-8"), re.DOTALL)
    assert match is not None
    payload = base64.b64decode("".join(match[1].split()), validate=True)
    assert hashlib.sha256(payload).hexdigest() == ARCHIVE_HASH
    with zipfile.ZipFile(io.BytesIO(payload)) as archive:
        upper_moments = {}
        for q, power in ((215, args.f215), (437, args.f437)):
            data = find_json(archive, f"/q{q}-")
            # A recursive augmenting path visits at most the number of vertices.
            sys.setrecursionlimit(max(sys.getrecursionlimit(), 2*len(data["points"])+10))
            upper_moments[q] = verify_dag(data, q, power, args.digits)
        if args.f215 == POWERS[215] and args.f437 == POWERS[437] and args.digits >= 9:
            check_odd_ceiling(archive, upper_moments, Fraction("0.7580761"))


if __name__ == "__main__":
    main()
