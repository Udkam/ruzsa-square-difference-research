"""Independent check of every outer edge and proposed terminal extension in the 19,23 square."""
from collections import Counter
from decimal import Decimal, localcontext
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
import sys

from check_low_word_deletion_corners import load_data


def coordinate_table(words, prime):
    alphabet = list(dict.fromkeys(tuple(word) for word in words))
    index = {word: i for i, word in enumerate(alphabet)}
    nonzero = {i * i % prime for i in range(1, prime)}
    # 0 fails the directed test, 1 is a nonzero square, 2 means equal low words.
    table = []
    for x in alphabet:
        row = bytearray()
        for y in alphabet:
            unequal = next(((b-a) % prime for a, b in zip(x, y) if a != b), 0)
            row.append(2 if unequal == 0 else int(unequal in nonzero))
        table.append(row)
    return [index[tuple(w)] for w in words], table


def direct_nested_certificate():
    data = load_data(437)
    points, widths = data["points"], data["width_numerators"]
    n = len(points)
    i19, t19 = coordinate_table([point[0] for point in points], 19)
    i23, t23 = coordinate_table([point[1] for point in points], 23)
    # Construct by direct pair tests, keeping successor lists only where a coordinate repeats.
    equal19 = [[] for _ in points]
    equal23 = [[] for _ in points]
    both_change = [[] for _ in points]
    starts = [0] * n
    edge_count = 0
    for a in range(n):
        r19, r23 = t19[i19[a]], t23[i23[a]]
        endpoint = starts[a] + widths[a]
        for b in range(n):
            left, right = r19[i19[b]], r23[i23[b]]
            if a == b or not (left and right):
                continue
            assert a < b
            starts[b] = max(starts[b], endpoint)
            (equal19 if left == 2 else equal23 if right == 2 else both_change)[a].append(b)
            edge_count += 1

    span = max(l+w for l, w in zip(starts, widths))
    assert edge_count == 2702580 and span == 9999999218567850
    ends = [l + w for l, w in zip(starts, widths)]
    terminals = [a for a in range(n) if not (equal19[a] or equal23[a] or both_change[a])]
    caps = [span * min((starts[b] for b in succ), default=span) for succ in both_change]
    changed = Counter()
    for x in terminals:
        low19 = min(starts[y] for y in range(n) if t19[i19[x]][i19[y]])
        low23 = min(starts[y] for y in range(n) if t23[i23[x]][i23[y]])
        for a in range(n):
            cap = caps[a]
            for b in equal19[a]:
                cap = min(cap, starts[b] * span + widths[b] * low19)
            for b in equal23[a]:
                cap = min(cap, starts[b] * span + widths[b] * low23)
            start = starts[a] * span + widths[a] * starts[x]
            old = widths[a] * widths[x]
            assert old <= cap - start
            if old < cap - start:
                changed[old, cap-start] += 1
    assert sum(changed.values()) == 11294 and len(changed) == 10400
    fingerprint = sha256("".join(f"{u},{v},{m}\n" for (u,v),m in sorted(changed.items()))
                         .encode("ascii")).hexdigest()
    print("terminal count", len(terminals), "revised count", sum(changed.values()),
          "distinct", len(changed), "hash", fingerprint)

    f = Fraction(340580217441, 5000000000000)
    alpha = Fraction(2368987, 3125000)
    with localcontext() as ctx:
        ctx.prec = 50
        fdec = Decimal(f.numerator) / f.denominator
        adec = Decimal(alpha.numerator) / alpha.denominator
        terms = {w for pair in changed for w in pair}
        logs = {w: Decimal(w).ln() for w in terms.union(widths)}
        log_span = Decimal(span).ln()
        base = sum((fdec * (logs[w] - log_span)).exp() for w in widths)
        powers = {w: (fdec * (logs[w] - 2 * log_span)).exp() for w in terms}
        gain = sum(m * (powers[v] - powers[u]) for (u,v),m in changed.items())
        combined = base * base + gain
        margin = combined.ln() - (2 * adec - 1) * 2 * Decimal(19**3 * 23**2).ln()
        print("uncorrected moment", base*base, "added moment", gain)
        print("437 logarithmic margin", margin)
        assert margin > Decimal("6.9e-12")
    contributions = [Fraction(a,b) for a,b in (
        (454797356289,2500000000000),(857695631807,10000000000000),
        (42881711639,400000000000),(891366358543,10000000000000),
        (210713043073,5000000000000),(4730914851,2000000000000),
        (4140357169,156250000000),(309849543359,2000000000000))]
    assert sum(contributions, f) - alpha == Fraction(59819,80000000000)


if __name__ == "__main__":
    direct_nested_certificate()
