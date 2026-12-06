"""Verify universal fractional blocker budgets on complete integer intervals."""

from itertools import combinations
from math import isqrt

from check_first_square_capacity_increment import clique_search


def square_conflict(left, right):
    gap = abs(left - right)
    return gap > 0 and isqrt(gap) ** 2 == gap


def conflict_set(candidate, old):
    return frozenset(x for x in old if any(square_conflict(x, y) for y in candidate))


def check_ambient(ambient, host, prime, residues, candidates, fractional):
    adjacency, _, exists = clique_search(ambient)
    assert not exists((1 << ambient) - 1, len(host) + 1)
    assert all(not square_conflict(x, y) for x, y in combinations(host, 2))
    outside = tuple(x for x in host if x % prime != residues[0] % prime)
    index = {x: i for i, x in enumerate(outside)}
    modulus = prime * prime
    fibres = [tuple(range(residue, ambient, modulus)) for residue in residues]
    baselines = [len(set(host).intersection(fibre)) for fibre in fibres]
    signatures = []
    for fibre in fibres:
        signatures.append({y: sum(1 << index[x] for x in conflict_set((y,), outside)) for y in fibre})

    for label, candidate, neighbours in candidates:
        assert len(candidate) == 1 + baselines[label]
        assert set(candidate).issubset(fibres[label])
        assert all(not square_conflict(x, y) for x, y in combinations(candidate, 2))
        assert conflict_set(candidate, outside) == frozenset(neighbours)

    events = [0, 0]
    small_minima = [[], []]
    for size in range(len(outside) + 1):
        for removed in combinations(outside, size):
            deletion = sum(1 << index[x] for x in removed)
            gains = []
            for label, fibre in enumerate(fibres):
                allowed = sum(1 << y for y in fibre if signatures[label][y] & ~deletion == 0)
                baseline = baselines[label]
                gain = 0
                while exists(allowed, baseline + gain + 1):
                    gain += 1
                gains.append(gain)
                if gain == 0:
                    continue
                events[label] += 1
                scale, guarantee, first = fractional
                shares = [first.get(x, scale // 2) for x in removed]
                if label == 1:
                    shares = [scale - share for share in shares]
                assert sum(shares) >= guarantee
                if size <= 2 and not any(set(previous).issubset(removed) for previous in small_minima[label]):
                    small_minima[label].append(removed)
            assert sum(gains) <= size
    return len(outside), events, small_minima


def check_matching_budget(ambient, host, prime, residues, candidates):
    modulus = prime * prime
    quotient_width = (ambient + modulus - 1) // modulus
    _, cliques, exists = clique_search(quotient_width)
    whole = (1 << quotient_width) - 1
    optimum = next(size for size in range(quotient_width, 0, -1) if exists(whole, size))
    pattern = next(cliques(whole, optimum))
    quotient_points = tuple(x for x in range(quotient_width) if pattern >> x & 1)
    palette_count = 2 * quotient_width - 1
    outside = tuple(x for x in host if x % prime != residues[0] % prime)
    payments = {x: [0] * len(residues) for x in outside}
    candidates_by_point = {}
    for label, residue in enumerate(residues):
        for y in range(residue, ambient, modulus):
            if y not in host:
                candidates_by_point[y] = label

    for shift in range(1 - quotient_width, quotient_width):
        selected = [residue + modulus * (u + shift) for label, residue in enumerate(residues)
                    for u in quotient_points if candidates_by_point.get(residue + modulus * (u + shift)) == label]
        assert all(not square_conflict(x, y) for x, y in combinations(selected, 2))
        match = {}

        def augment(target, visited):
            for x in host:
                if x in visited or not square_conflict(target, x):
                    continue
                visited.add(x)
                if x not in match or augment(match[x], visited):
                    match[x] = target
                    return True
            return False

        assert all(augment(target, set()) for target in selected)
        for x in outside:
            if x in match:
                payments[x][candidates_by_point[match[x]]] += 1

    assert all(sum(shares) <= palette_count for shares in payments.values())
    for label, candidate, neighbours in candidates:
        baseline = {x for x in host if x % modulus == residues[label]}
        added = len(set(candidate) - baseline)
        replaced = len(baseline - set(candidate))
        paid = sum(payments[x][label] for x in neighbours)
        assert paid >= optimum * added - palette_count * replaced
    return palette_count, optimum


if __name__ == "__main__":
    host64 = (0, 3, 6, 11, 13, 24, 30, 35, 43, 48, 50, 53, 56, 58, 61, 63)
    candidates64 = ((0, (1,), (0, 50)), (1, (16,), (0,)), (1, (41,), (50,)))
    result64 = check_ambient(64, host64, 5, (1, 16), candidates64, (6, 4, {0: 2, 50: 2}))
    print("Width 64: outside labels, unit events, small minimal deletions", result64)

    host66 = (0, 2, 8, 13, 20, 26, 28, 31, 34, 39, 41, 46, 52, 58, 60, 63, 65)
    candidates66 = ((0, (13, 21, 45, 65), (20, 46)), (0, (5, 13, 37, 65), (28, 46)),
                    (1, (19, 31, 39, 63), (20, 28)), (1, (23, 31, 55, 63), (46,)))
    result66 = check_ambient(66, host66, 2, (1, 3), candidates66,
                             (10, 8, {8: 2, 20: 6, 28: 6, 46: 2, 58: 6}))
    assert result66[2] == [[(8, 58), (20, 46), (28, 46), (28, 52)],
                           [(8,), (46,), (20, 28), (34, 52)]]
    print("Width 66: outside labels, unit events, small minimal deletions", result66)
    print("Translated quotient palettes and guaranteed incidences per candidate",
          check_matching_budget(64, host64, 5, (1, 16), candidates64),
          check_matching_budget(66, host66, 2, (1, 3), candidates66))
