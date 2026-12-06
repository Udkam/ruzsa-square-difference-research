"""Exact finite checks of two independently and jointly used prime periods."""

from collections import Counter
from itertools import combinations
from math import isqrt

from check_peak_valley_covers import D


def free(points):
    return all(isqrt(y-x)**2 != y-x for x, y in combinations(sorted(set(points)), 2))


def periodic(points, period, k):
    residues = {(a-b) % period for a in points for b in points}
    return all(r*r % period not in residues for r in range(1, isqrt(k*period)+1))


def main():
    x, k = 28, 2
    peak = (0, 2, 5, 7, 10, 12, 15, 17, 20, 22)
    assert len(peak) == D(x) and free(peak)
    primes = [n for n in range(x, 2*x) if all(n % v for v in range(2, isqrt(n)+1))]
    counts, certificates = Counter(), {}
    for p, q in combinations(primes, 2):
        best_individual = best_common = ()
        for mask in range(1 << len(peak)):
            b = tuple(v for i, v in enumerate(peak) if mask >> i & 1)
            individual = periodic(b, p, k) and periodic(b, q, k)
            if not individual:
                continue
            if len(b) > len(best_individual):
                best_individual = b
            cells = [v+t for v in b for t in (0, p, q, p+q)]
            if len(cells) == len(set(cells)) and free(cells) and len(b) > len(best_common):
                best_common = b
        counts[len(best_common)] += 1
        certificates[p, q] = best_individual, best_common
    assert certificates[37, 53] == ((0, 2, 7, 15, 20, 22), ())
    assert certificates[31, 53] == ((0, 2, 10, 12), (0, 2, 10, 12))
    print("Maximum common seed histogram:", sorted(counts.items()))
    for pair in ((37, 53), (31, 53)):
        print("Periods, largest individual and joint seeds:", pair, certificates[pair])


if __name__ == "__main__":
    main()

