"""Check sparse bad triples and congruence coalitions on exact hosts."""

from collections import Counter
from itertools import combinations, islice, product
from math import isqrt, log2

from check_antipodal_short_square_matchings import divisor_count
from check_first_square_capacity_increment import clique_search
from check_record_middle_digit_roots import capacities_from_ends, points
from check_three_window_square_blockers import exterior_pair_neighbors, is_square_distance


def odd_prime_at_scale(length, radius):
    prime = 3
    while 4 * prime * prime * radius <= length * length or any(
            prime % d == 0 for d in range(2, isqrt(prime) + 1)):
        prime += 2
    return prime


def bad_hyperedges(host, start, length, cell_width, radius):
    old = tuple(a for a in host if start <= a < start + length)
    counts = Counter((a - start) // cell_width for a in old)
    candidates = {y for a, b in combinations(old, 2) for y in exterior_pair_neighbors(a, b)
                  if y <= start - radius or y >= start + length - 1 + radius}
    prime = odd_prime_at_scale(length, radius)
    bad = set()
    real_triples = 0
    for y in candidates:
        blockers = tuple(a for a in old if is_square_distance(y, a))
        residues = Counter(a % prime for a in blockers)
        assert max(residues.values(), default=0) <= 2
        indices = sorted({(a - start) // cell_width for a in blockers})
        bad.update(combinations(indices, 3))
        real_triples += len(blockers) >= 3
    return old, counts, candidates, bad, prime, real_triples


def check_parent(host, start, length, cell, radius, capacities):
    old, counts, candidates, bad, prime, real_triples = bad_hyperedges(host, start, length, cell, radius)
    cap = capacities[cell]
    assert all(size <= cap for size in counts.values())
    root_window = 1 + length // isqrt(radius)
    tau = max(divisor_count(d) for d in range(1, length))
    degree = Counter((i, j) for i, j, _ in bad)
    for (i, j), number in degree.items():
        assert number <= 4 * counts[i] * counts[j] * tau * root_window
        assert number <= 32 * root_window ** 2 * log2(2 + root_window)
    budget = sum(min(counts[i], counts[j], counts[k]) for i, j, k in bad)
    assert budget <= 4 * cap * tau * root_window * len(old) ** 2

    residue_sizes = Counter(a % prime for a in old)
    chosen, size = max(residue_sizes.items(), key=lambda item: item[1], default=(0, 0))
    selected = [a for a in old if a % prime == chosen]
    assert prime * size >= len(old)
    assert all(sum(is_square_distance(y, a) for a in selected) <= 2 for y in candidates)
    assert len({(a - start) // cell for a in selected}) * min(cap, (cell + prime - 1) // prime) >= size

    if len(counts) <= 12:
        indices = tuple(sorted(counts))
        best = 0
        for included in product((False, True), repeat=len(indices)):
            kept = {i for i, on in zip(indices, included) if on}
            if all(not {i, j, k} <= kept for i, j, k in bad):
                best = max(best, sum(counts[i] for i in kept))
        assert best >= len(old) - budget
    return len(bad), real_triples, len(selected)


if __name__ == "__main__":
    adjacency, cliques, extendable = clique_search(97)
    capacities = capacities_from_ends(97, adjacency, extendable)
    totals = Counter()
    for width in (23, 35, 48, 58, 73, 92, 97):
        for mask in islice(cliques((1 << width) - 1, capacities[width]), 3):
            host = points(mask)
            for length in (12, 20, 32, 48):
                if length > width:
                    continue
                for start in (0, (width - length) // 2, width - length):
                    for cell in (1, 2, 3):
                        bad, triples, selected = check_parent(host, start, length, cell, length, capacities)
                        totals.update(configurations=1, bad=bad, real_triples=triples, congruence_sites=selected)
    assert totals["bad"] and totals["real_triples"]
    print("Exact occupied-cell hypergraphs and modular coalitions", dict(totals))
