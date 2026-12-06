"""Exact finite checks for long-conflict cuts and planned endpoint bands."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import isqrt, prod

from check_ordered_point_repair import actual_conflicts, square_residues
from check_ordered_variable_period_renewal import squarefree_kernel
from check_stable_thin_wing_square_cuts import exact_intervals


def check_localized_repair(rows, weights, distances, capacity):
    predecessors = actual_conflicts(rows)
    point_weight = {
        x: weight for (_, _, points), weight in zip(rows, weights) for x in points
    }
    long_deleted, band_deleted, long_cost, band_cost = set(), set(), 0, 0
    for (modulus, _, points), weight, distance in zip(rows, weights, distances):
        targets = sorted(points, reverse=True)
        sources = [{x for x in predecessors[y] if y - x > distance} for y in targets]
        assert all(right <= left for left, right in zip(sources, sources[1:]))
        source_weights = [sum(point_weight[x] for x in incoming) for incoming in sources]
        cut_options = [tail * weight + cost for tail, cost in enumerate(source_weights + [0])]
        tail = min(range(len(cut_options)), key=cut_options.__getitem__)
        cut_cost = cut_options[tail]
        long_volume = weight * sum(source_weights)
        assert cut_cost ** 2 <= 2 * long_volume
        long_cost += cut_cost
        long_deleted.update(targets[:tail])
        if tail == len(targets):
            continue

        end = targets[tail]
        long_deleted.update(sources[tail])
        endpoint_band = {y for y in points if end - distance < y <= end}
        squarefree = squarefree_kernel(modulus)
        period = modulus * squarefree
        interval_length = (distance + period - 1) // period
        assert len(endpoint_band) <= squarefree * capacity[interval_length]
        band_deleted.update(endpoint_band)
        band_cost += weight * len(endpoint_band)

    removed = long_deleted | band_deleted
    assert sum(point_weight[x] for x in long_deleted) <= long_cost
    assert sum(point_weight[x] for x in removed) <= long_cost + band_cost
    assert all(y in removed or incoming <= removed for y, incoming in predecessors.items())
    return len(rows), len(removed), len(band_deleted - long_deleted)


def check_exact_layouts(capacity, hosts):
    layouts = targets = effective_bands = improves_global_cut = 0
    modulus_tables = ((4,), (9,), (25,), (4, 6, 8, 9), (3, 5, 10, 15))
    for width in range(19, len(hosts)):
        for moduli in modulus_tables:
            grouped = defaultdict(set)
            for i, x in enumerate(sorted(hosts[width])):
                modulus = moduli[i % len(moduli)]
                grouped[modulus, x % modulus].add(x)
            rows = [(m, c, points) for (m, c), points in sorted(grouped.items())]
            count = len(rows)
            fractional = tuple(Fraction((i + 1) % 7 + 1, (i + 3) % 5 + 1) for i in range(count))
            for weights in ((1,) * count, fractional):
                _, baseline, _ = check_localized_repair(rows, weights, [0] * count, capacity)
                distance_lists = (
                    [0] * count,
                    [width // 5] * count,
                    [width // 2] * count,
                    [(i * 13 + width) % (width + 1) for i in range(count)],
                )
                for distances in distance_lists:
                    route_count, removed, extra = check_localized_repair(
                        rows, weights, distances, capacity
                    )
                    layouts += 1
                    targets += route_count
                    effective_bands += extra > 0
                    improves_global_cut += removed < baseline
    return layouts, targets, effective_bands, improves_global_cut


def check_guarded_clusters(hosts):
    cases = arc_count = tested_arcs = 0
    for prime in (3, 7, 11, 13):
        residues = {r * r % prime for r in range(1, prime)}
        modulus = 25 * prime ** 2
        for width in range(24, len(hosts), 3):
            shift = 25 * (width + 2) + 2
            core = {25 * x for x in hosts[width]}
            grouped = defaultdict(set)
            for x in hosts[width]:
                y = shift + 25 * x
                grouped[y % modulus].add(y)
            rows = [(25, 0, core)] + [(modulus, c, points) for c, points in grouped.items()]
            full_host = set.union(*(points for _, _, points in rows))
            assert all(isqrt(y - x) ** 2 != y - x for x, y in combinations(sorted(full_host), 2))
            predecessors = actual_conflicts(rows)
            assert all(not predecessors[x] for x in core)
            assert all(not (predecessor & core) for predecessor in predecessors.values())
            seed = sorted(hosts[width])
            middle = len(seed) // 2
            early, late = seed[:middle], seed[middle:]
            for x in early:
                for y in late:
                    if (y - x) % prime in residues:
                        assert shift + 25 * x in predecessors[shift + 25 * y]
                        tested_arcs += 1
            cases += 1
            arc_count += sum(map(len, predecessors.values()))
    return cases, arc_count, tested_arcs


def test_multimodulus_kernel(hosts):
    checked_terms = beyond_width = forced_arcs = 0
    for primes in ((3, 7), (3, 5, 11), (3, 5, 7, 11)):
        characters = {
            p: [0] + [1 if residue in square_residues(p) else -1 for residue in range(1, p)]
            for p in primes
        }
        for width in range(33, len(hosts), 3):
            for sector_modulus in (1, 4, 8):
                sectors, rows = defaultdict(list), defaultdict(set)
                for i, x in enumerate(sorted(hosts[width])):
                    prime = primes[i % len(primes)]
                    rough_part = prime ** (1 + i % 2)
                    if i % 3 == 0:
                        rough_part *= primes[(i + 1) % len(primes)]
                    modulus = (sector_modulus if i % 2 else 1) * rough_part
                    rows[modulus, x % modulus].add(x)
                    sectors[x % sector_modulus].append(x)
                predecessors = actual_conflicts([(m, c, points) for (m, c), points in rows.items()])
                for sector in sectors.values():
                    quarter = len(sector) // 4
                    if not quarter:
                        continue
                    early, late = sector[:quarter], sector[-quarter:]
                    pairs = [(x, y) for x in early for y in late]
                    joint = [
                        (x, y) for x, y in pairs
                        if all(characters[p][(y - x) % p] == 1 for p in primes)
                    ]
                    assert all(x in predecessors[y] for x, y in joint)
                    forced_arcs += len(joint)
                    total_expansion = 0
                    for states in product((0, 1, 2), repeat=len(primes)):
                        character_part = prod(p for p, state in zip(primes, states) if state == 1)
                        diagonal_part = prod(p for p, state in zip(primes, states) if state == 2)
                        modulus = character_part * diagonal_part
                        coefficient = (-1) ** states.count(2)
                        term = sum(
                            prod(characters[p][(y - x) % p] for p, state in zip(primes, states)
                                 if state == 1)
                            for x, y in pairs if (y - x) % diagonal_part == 0
                        )
                        cap_early = max(Counter(x % modulus for x in early).values())
                        cap_late = max(Counter(y % modulus for y in late).values())
                        assert term ** 2 <= character_part * cap_early * cap_late * len(pairs)
                        if modulus > width:
                            assert cap_early == cap_late == 1
                            beyond_width += 1
                        total_expansion += coefficient * term
                        checked_terms += 1
                    assert total_expansion == 2 ** len(primes) * len(joint)
    return checked_terms, beyond_width, forced_arcs


if __name__ == "__main__":
    capacities, exact_hosts = exact_intervals(67)
    print("exact layouts, target cuts, active bands, improved point counts", check_exact_layouts(capacities, exact_hosts))
    print("guarded clusters, modular arcs, verified prime lifts", check_guarded_clusters(exact_hosts))
    print("multimodulus expansion terms, above the host width, forced arcs", test_multimodulus_kernel(exact_hosts))
