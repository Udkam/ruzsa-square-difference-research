"""Check separator factorization and overlap budgets on actual square-free sets."""

from collections import Counter, defaultdict
from decimal import Decimal, getcontext
from fractions import Fraction
from itertools import product
from math import prod
from random import Random

from check_stable_thin_wing_square_cuts import exact_intervals


getcontext().prec = 55
TOLERANCE = Decimal("1e-45")


def entropy(counter, total):
    return sum(
        (probability := Decimal(mass) / total) * -probability.ln()
        for mass in counter.values() if mass
    )


def check_shannon_budget(cells, digit_vectors, positions, sections, perturbed):
    joint = {}
    total_z = Counter()
    total_x = Counter()
    projected = [Counter() for _ in range(len(positions) - 1)]
    for key, words in cells.items():
        for word, mass in words.items():
            if perturbed and sum(word) % 3 == 0:
                mass *= 3
            joint[key, word] = mass
            total_z[key] += mass
            total_x[word] += mass
            for i, (a, b) in enumerate(zip(positions, positions[1:])):
                projected[i][key, word[a:b]] += mass
    total = sum(total_z.values())
    overlap = sum(
        min(Fraction(1, len(digit_vectors)), Fraction(total_x[word], total))
        for word in digit_vectors
    )
    omega = Decimal(overlap.numerator) / overlap.denominator
    entropy_z = entropy(total_z, total)
    correlation = sum(entropy(project, total) for project in projected)
    correlation -= entropy(joint, total) + (len(projected) - 1) * entropy_z
    if not perturbed:
        assert abs(correlation) <= TOLERANCE
        assert entropy_z + TOLERANCE >= omega * (
            (Decimal(len(digit_vectors)) / sections).ln() + len(projected) * omega.ln()
        )
    else:
        assert correlation > TOLERANCE
    entropy_error = entropy({0: overlap.numerator, 1: overlap.denominator - overlap.numerator}, overlap.denominator)
    assert entropy_z + (len(projected) - 1) * correlation + TOLERANCE >= omega * (
        (Decimal(len(digit_vectors)) / sections).ln() + omega.ln()
    ) - (len(projected) - 1) * entropy_error


def hidden_process(base, length, width, seed):
    random = Random(seed)
    initial = tuple(random.randint(1, 4) for _ in range(width))
    kernels, row_sums = [], []
    for time in range(length):
        row_sum = base * width + time + 5
        matrix = []
        for _ in range(width):
            row = [1] * (base * width)
            for _ in range(row_sum - len(row)):
                row[random.randrange(len(row))] += 1
            matrix.append(row)
        kernels.append(matrix)
        row_sums.append(row_sum)
    denominator = sum(initial) * prod(row_sums)
    numerators = []
    for states in product(range(width), repeat=length + 1):
        for word in product(range(base), repeat=length):
            mass = initial[states[0]] * prod(
                kernels[t][states[t]][width * word[t] + states[t + 1]] for t in range(length)
            )
            numerators.append((states, word, mass))
    assert sum(mass for _, _, mass in numerators) == denominator
    return numerators, denominator


def check_separator(base, length, width, seed, cuts, host, capacities):
    numerators, denominator = hidden_process(base, length, width, seed)
    positions = (0, *cuts, length)
    block_count = len(positions) - 1
    sections = prod(capacities[base ** (b - a)] for a, b in zip(positions, positions[1:]))
    cells = defaultdict(Counter)
    for states, word, mass in numerators:
        key = tuple(states[t] for t in cuts)
        cells[key][word] += mass
    mass_by_separator = {key: sum(words.values()) for key, words in cells.items()}
    for key, words in cells.items():
        marginals = [Counter() for _ in range(block_count)]
        for word, mass in words.items():
            for i, (a, b) in enumerate(zip(positions, positions[1:])):
                marginals[i][word[a:b]] += mass
        for word, mass in words.items():
            assert mass * mass_by_separator[key] ** (block_count - 1) == prod(
                marginals[i][word[a:b]] for i, (a, b) in enumerate(zip(positions, positions[1:]))
            )
    all_words = Counter()
    for words in cells.values():
        all_words.update(words)
    digit_vectors = {
        tuple(x // base ** i % base for i in range(length)) for x in host
    }
    overlap = sum(
        min(Fraction(1, len(host)), Fraction(all_words[word], denominator))
        for word in digit_vectors
    )
    assert overlap ** block_count * len(host) <= len(cells) * sections
    check_shannon_budget(cells, digit_vectors, positions, sections, perturbed=False)
    check_shannon_budget(cells, digit_vectors, positions, sections, perturbed=True)
    typical_checks = 0
    chosen_mass = 0
    for size, mass in enumerate(sorted(mass_by_separator.values(), reverse=True), start=1):
        chosen_mass += mass
        offset = overlap - Fraction(denominator - chosen_mass, denominator)
        if offset > 0:
            assert offset ** block_count * len(host) <= size * sections
            typical_checks += 1
    return sum(len(words) for words in cells.values()), typical_checks


def check_left_records(capacities):
    thresholds = (Fraction(201, 200), Fraction(21, 20), Fraction(11, 10),
                  Fraction(23, 20), Fraction(7, 6), Fraction(6, 5))
    record_checks = block_checks = 0
    for threshold in thresholds:
        numerator, denominator = threshold.numerator, threshold.denominator
        n = next(u for u in range(1, len(capacities))
                 if (denominator * capacities[u]) ** 3 >= numerator ** 3 * u ** 2)
        peak = capacities[n]
        assert (denominator * (peak - 1)) ** 3 < numerator ** 3 * n ** 2
        for u in range(1, n):
            assert capacities[u] ** 3 * n ** 2 < peak ** 3 * u ** 2
            record_checks += 1
        for base in (4, 9):
            length, power = 0, 1
            while power < n:
                length += 1
                power *= base
            for start in range(length):
                for width in range(1, min(length - 1, length - start) + 1):
                    gaps = (start, length - start - width)
                    gap_count = sum(gap > 0 for gap in gaps)
                    gap_capacity = prod(capacities[base ** gap] for gap in gaps)
                    assert (gap_capacity ** 3 * n ** (2 * gap_count)
                            <= peak ** (3 * gap_count) * base ** (2 * sum(gaps)))
                    block_checks += 1
    return record_checks, block_checks


if __name__ == "__main__":
    capacities, hosts = exact_intervals(81)
    factorized = typical = instances = 0
    params = [
        (4, 3, n, cuts) for n in (19, 34, 61) for cuts in ((1,), (2,), (1, 2))
    ] + [(9, 2, n, (1,)) for n in (49, 67, 81)]
    for (base, length, n, cuts), width, seed in product(params, (2, 3), (1, 7, 13)):
        local, local_typical = check_separator(
            base, length, width, seed, cuts, hosts[n], capacities
        )
        factorized += local
        typical += local_typical
        instances += 1
    print(f"{instances} real interval hidden-process models, {factorized} exact conditional factorization checks")
    print(f"{typical} exact separator typical-mass inequalities")
    print(f"{2 * instances} high-precision entropy inequalities with and without residual dependence")
    records, blocks = check_left_records(capacities)
    print(f"{records} exact left-record comparisons and {blocks} positioned block-capacity checks")
