from itertools import combinations
from math import comb, isqrt, prod
from random import Random


def check_layout(primes, labels, lifts):
    dimension = len(primes)
    vertices = 1 << dimension
    modulus = prod(primes)
    basis = [
        (modulus // prime) * pow(modulus // prime, -1, prime)
        for prime in primes
    ]
    positions = [
        sum(basis[i] * labels[i][(vertex >> i) & 1] for i in range(dimension))
        % modulus
        + modulus * lifts[vertex]
        for vertex in range(vertices)
    ]
    assert len(set(positions)) == vertices
    assert all(
        position % prime == labels[i][(vertex >> i) & 1]
        for vertex, position in enumerate(positions)
        for i, prime in enumerate(primes)
    )
    span = max(positions) - min(positions) + 1
    full_mask = vertices - 1
    mask_products = [
        prod(prime for i, prime in enumerate(primes) if mask >> i & 1)
        for mask in range(vertices)
    ]
    neighbours = [[] for _ in range(vertices)]
    square_edges = 0
    directional = [
        (i, pow((labels[i][1] - labels[i][0]) % prime, (prime - 1) // 2, prime) != 1)
        for i, prime in enumerate(primes)
        if prime % 4 == 3
    ]
    weights = [
        sum(((vertex >> i) & 1) ^ flip for i, flip in directional)
        for vertex in range(vertices)
    ]
    for u, v in combinations(range(vertices), 2):
        difference = abs(positions[u] - positions[v])
        if isqrt(difference) ** 2 == difference:
            neighbours[u].append(v)
            neighbours[v].append(u)
            square_edges += 1
            left, right = (u, v) if positions[u] < positions[v] else (v, u)
            assert all(
                (((left >> i) & 1) ^ flip) <= (((right >> i) & 1) ^ flip)
                for i, flip in directional
            )
            assert weights[right] - weights[left] >= (u ^ v).bit_count() - (
                dimension - len(directional)
            )

    tests = [0, 0, 0]
    for center, adjacent in enumerate(neighbours):
        for u, v in combinations(adjacent, 2):
            left = full_mask ^ (center ^ u)
            right = full_mask ^ (center ^ v)
            divisor = mask_products[full_mask ^ (u ^ v)] * mask_products[left & right]
            difference = abs(positions[u] - positions[v])
            assert 0 < difference < span and difference % divisor == 0
            tests[0] += 1

        heavy = sum(1 << i for i in range(dimension // 2, dimension))
        light_size = dimension - heavy.bit_count()
        light_max_prime = primes[light_size - 1]
        by_distance = [[] for _ in range(dimension + 1)]
        for vertex in adjacent:
            by_distance[(center ^ vertex).bit_count()].append(vertex)
        for distance, layer in enumerate(by_distance):
            agreement = dimension - distance
            for exchanges in range(min(agreement, distance) + 1):
                if span * max(primes) ** (6 * exchanges) < modulus * min(primes) ** agreement:
                    volume = comb(agreement, exchanges) * comb(distance, exchanges)
                    assert len(layer) * volume <= comb(dimension, agreement)
                    tests[1] += 1

            by_heavy_agreement = {}
            for vertex in layer:
                pattern = (full_mask ^ (center ^ vertex)) & heavy
                by_heavy_agreement[pattern] = by_heavy_agreement.get(pattern, 0) + 1
            for pattern, count in by_heavy_agreement.items():
                light_agreement = agreement - pattern.bit_count()
                light_difference = light_size - light_agreement
                for exchanges in range(min(light_agreement, light_difference) + 1):
                    if span * light_max_prime ** (4 * exchanges) < modulus * mask_products[pattern]:
                        volume = comb(light_agreement, exchanges) * comb(light_difference, exchanges)
                        assert count * volume <= comb(light_size, light_agreement)
                        tests[2] += 1
    return vertices * (vertices - 1) // 2, square_edges, tests


def main():
    generator = Random(20261127)
    prime_tables = [
        (2, 3, 5),
        (2, 3, 5, 7),
        (3, 5, 7, 11, 13),
        (5, 7, 11, 13, 17, 19),
        (7, 11, 13, 17, 19, 23, 29),
        (5, 13, 17, 29, 37, 41, 53, 61),
        (3, 5, 7, 17, 41, 97, 257, 1031),
        (3, 7, 11, 19, 23, 31, 43, 47),
        (29, 31, 37, 41, 43, 47, 53, 59, 61),
    ]
    totals = [0] * 5
    for primes in prime_tables:
        for experiment in range(4):
            labels = [
                (0, 1) if experiment == 0 else tuple(generator.sample(range(prime), 2))
                for prime in primes
            ]
            lifts = [
                0 if experiment < 2 else generator.randrange(experiment + 2)
                for _ in range(1 << len(primes))
            ]
            pairs, edges, tests = check_layout(primes, labels, lifts)
            totals = [a + b for a, b in zip(totals, [pairs, edges, *tests])]
    assert min(totals) > 0
    print("integer pairs, square edges, common neighbours, full layers, heavy layers")
    print(*totals)


if __name__ == "__main__":
    main()
