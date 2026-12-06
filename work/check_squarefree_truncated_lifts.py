"""Verify local-to-global carry detection against actual square residues."""

from math import gcd


def check_period(period, primes):
    modulus = period**2
    squares = {i*i % modulus for i in range(modulus)}
    low_squares = {i*i % period for i in range(period)}
    threshold = period // min(primes)
    comparisons = 0
    missed_pairs = 0
    observed = set()
    for k in range(1, period):
        observed.update((s - k*period) % modulus for s in squares)
        for difference in range(modulus):
            low = difference % period
            if low not in low_squares:
                assert difference not in observed
            elif not low:
                assert (difference in observed) == (0 < (-difference//period) % period <= k)
            else:
                common = gcd(difference, period)
                if k >= common:
                    assert difference in observed
            comparisons += 1
        if k < threshold:
            witness = next(d for d in range(0, modulus, threshold**2)
                           if d % min(primes) == 1)
            assert witness % period in low_squares and witness % period != 0
            assert all(d % modulus not in observed for d in (0, witness, -witness))
            missed_pairs += 1
    return comparisons, missed_pairs


def best_low_code(period):
    squares = {v*v % period for v in range(period)}
    best = []

    def extend(current, candidates):
        nonlocal best
        if len(current) > len(best):
            best = current.copy()
        while len(current) + len(candidates) > len(best):
            a = candidates.pop()
            remaining = [b for b in candidates
                         if (a-b) % period not in squares and (b-a) % period not in squares]
            extend([*current, a], remaining)

    extend([], list(range(period)))
    return best


def check_template(period, k):
    base = best_low_code(period)
    labels = [a + period*j*(k+1) for a in base for j in range(period//(k+1))]
    squares = {i*i % (period**2) for i in range(period**2)}
    assert all((a-b+j*period) % (period**2) not in squares
               for a in labels for b in labels for j in range(1, k+1))
    return len(base), len(labels)


if __name__ == "__main__":
    counts = [check_period(n, ps) for n, ps in
              ((5, [5]), (15, [3, 5]), (21, [3, 7]), (35, [5, 7]), (105, [3, 5, 7]))]
    print("individual directed carry tests:", sum(c[0] for c in counts))
    print("two-label counterexamples below the threshold:", sum(c[1] for c in counts))
    for n, k in ((15, 5), (21, 7), (35, 7), (35, 18)):
        print(f"P={n}, K={k}: r(P), constructed size = {check_template(n, k)}")
