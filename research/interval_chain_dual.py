"""Rigorous chain-distribution upper bounds for the two fixed interval DAGs."""

import argparse
import base64
import hashlib
import io
import math
import re
import sys
import zipfile
from fractions import Fraction
from pathlib import Path

from interval_moment_dual import (
    DEFAULT_POWERS, FlowNetwork, check_odd_ceiling, coefficient, cover_edges, decimal_endpoint,
)
from verify_interval_repacking import (
    ARCHIVE_HASH, POWERS, SCALE, ceil_div, earliest, find_json, fixed_policy_ceiling, incoming, log_bounds,
    power_lower, repack,
)


def chain_distribution(widths, covers, masks, weights, slack, tolerance):
    """Find an exact probability distribution on chains via a bounded flow."""
    n = len(widths)
    den = math.lcm(*(w.denominator for w in widths))
    nums = [int(w*den) for w in widths]
    starts = earliest(masks, nums)
    ticks = math.ceil(slack*den)
    source, sink = 2*n, 2*n+1
    supersource, supersink = sink+1, sink+2
    network = FlowNetwork(supersink+1)
    balance = [0]*(sink+1)
    total = round(sum(a*w for a, w in zip(weights, widths)))
    low = [math.floor(a*(1-tolerance)) for a in weights]
    high = [math.ceil(a*(1+tolerance)) for a in weights]
    for i in range(n):
        network.add(i, i+n, high[i]-low[i])
        balance[i] -= low[i]
        balance[i+n] += low[i]
    for i in range(n):
        if starts[i] <= ticks:
            network.add(source, i, total)
    for i in range(n):
        if den-starts[i]-nums[i] <= ticks:
            network.add(n+i, sink, total)
    for i, j in covers:
        if starts[j]-starts[i]-nums[i] <= ticks:
            network.add(n+i, j, total)
    # Close the return arc at exactly 'total' and absorb all fixed lower
    # bounds into the imbalances before solving an ordinary maximum flow.
    balance[sink] -= total
    balance[source] += total
    original_edges = len(network.original)
    for i, amount in enumerate(balance):
        if amount > 0:
            network.add(supersource, i, amount)
        elif amount < 0:
            network.add(i, supersink, -amount)
    value, _ = network.solve(supersource, supersink)
    if value != sum(v for v in balance if v > 0):
        return None

    # Check the recovered source-to-sink flow on the original split DAG.
    net = [0]*(sink+1)
    counts = []
    for e in range(original_edges):
        v, u = network.to[2*e:2*e+2]
        flow = network.residual[2*e+1]
        if e < n:
            assert (u, v) == (e, n+e)
            flow += low[e]
            assert 0 < flow <= total
            counts.append(flow)
        net[u] -= flow
        net[v] += flow
    assert net[source] == -total and net[sink] == total
    assert all(v == 0 for v in net[:2*n])
    return [Fraction(c, total) for c in counts], total


def holder_upper(probability, f):
    """Prove an upper endpoint for (sum_i pi_i^(-f/(1-f)))^(1-f)."""
    target_power = f/(1-f)
    terms_upper = 0
    for x in probability:
        root = power_lower(x, target_power/16)
        assert root > 0
        terms_upper += ceil_div(SCALE**17, root**16)
    total = Fraction(terms_upper, SCALE)
    log_upper = (1-f)*log_bounds(total)[1]
    lo, hi = 0, math.ceil(total)*10**15
    while lo+1 < hi:
        mid = (lo+hi)//2
        if log_bounds(Fraction(mid, 10**15))[0] >= log_upper:
            hi = mid
        else:
            lo = mid
    result = Fraction(hi, 10**15)
    assert log_bounds(result)[0] >= log_upper
    return result


def verify_chain_dag(data, q, f):
    widths = repack(data)
    masks = incoming(data["points"], data["primes"], 1)
    covers, _ = cover_edges(masks)
    weights = [coefficient(w, f, 10**9) for w in widths]
    lower = Fraction(sum(power_lower(w, f) for w in widths), SCALE)
    trials = {215: [(Fraction(1, 10**6), Fraction(3, 10**4))],
              437: [(Fraction(1, 10**5), Fraction(3, 10**4)),
                    (Fraction(3, 10**7), Fraction(5, 10**4))]}
    uppers = []
    distributions = []
    for slack, tolerance in trials[q]:
        result = chain_distribution(widths, covers, masks, weights, slack, tolerance)
        if result is None:
            continue
        probability, total = result
        distributions.append(probability)
        upper = holder_upper(probability, f)
        assert lower <= upper
        print(f"q={q} chain_flow={total} slack={slack} tolerance={tolerance} "
              f"moment_upper={decimal_endpoint(upper, 15, upper=True)} "
              f"relative_gap_upper={decimal_endpoint((upper-lower)/lower, 15, upper=True)}",
              flush=True)
        uppers.append(upper)
    assert uppers, "No chain distribution was found for the requested proposals"
    if len(distributions) > 1:
        probability = [sum(column)/len(distributions) for column in zip(*distributions)]
        upper = holder_upper(probability, f)
        assert lower <= upper
        print(f"q={q} mixed_distributions={len(distributions)} "
              f"moment_upper={decimal_endpoint(upper, 15, upper=True)} "
              f"relative_gap_upper={decimal_endpoint((upper-lower)/lower, 15, upper=True)}",
              flush=True)
        uppers.append(upper)
    return min(uppers)


def main():
    if not __debug__:
        raise RuntimeError("Run without -O or -OO to keep all certificate checks.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    args = parser.parse_args()
    text = args.source.read_text(encoding="utf-8")
    match = re.search(r'PAYLOAD\s*=\s*"""(.*?)"""', text, re.DOTALL)
    assert match is not None
    raw = base64.b64decode("".join(match[1].split()), validate=True)
    assert hashlib.sha256(raw).hexdigest() == ARCHIVE_HASH
    with zipfile.ZipFile(io.BytesIO(raw)) as archive:
        upper_moments = {}
        for q, f in DEFAULT_POWERS.items():
            data = find_json(archive, f"/q{q}-")
            sys.setrecursionlimit(max(sys.getrecursionlimit(), 2*len(data["points"])+10))
            upper_moments[q] = verify_chain_dag(data, q, f)
        ceiling = Fraction("0.758075831980")
        check_odd_ceiling(archive, upper_moments, ceiling)
        _, growth = fixed_policy_ceiling(find_json(archive, "/binary-cert-"), ceiling)
        budget = sum(POWERS.values())
        assert budget < ceiling
        print(f"fixed nine-component tests: ceiling={ceiling}, "
              f"reference budget sum={budget}, binary multiplier < {growth}")


if __name__ == "__main__":
    main()
