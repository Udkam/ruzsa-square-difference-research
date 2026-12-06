"""Check the anchored deletion price and exact reconstruction from legal square probes."""
from math import isqrt
from random import Random

from check_wide_exchange_paths import maximum_independent


def square(distance):
    return distance > 0 and isqrt(distance) ** 2 == distance


def verify_prices():
    rng = Random(402641)
    checks = 0
    for length in range(6, 36):
        old = set(next(maximum_independent(range(length), all_optima=True)))
        region = list(range(length - 3, length + 11))
        candidates = [y for y in region if y not in old]
        for _ in range(16):
            weight = {y: rng.randrange(8) for y in candidates}
            price = sum(max((weight[y] for y in candidates if square(abs(y - a))), default=0)
                        for a in old)
            layer_price = layer_gain = 0
            for threshold in range(1, 8):
                layer = [y for y in candidates if weight[y] >= threshold]
                deleted = {a for a in old if any(square(abs(y - a)) for y in layer)}
                layer_price += len(deleted)
                layer_gain += len(layer) - len(deleted)
            assert price == layer_price
            assert sum(weight.values()) - price == layer_gain
            checks += 1
    length = 29
    assert maximum_independent(range(length)) == 10
    assert length - 2 * maximum_independent(range(length)) == 9
    print(f"{checks} exact layer-price comparisons; fractional gain 9/2 at width 29")


def verify_probes():
    rng = Random(613581)
    count = 0
    for length in (2290, 3901, 10003, 16017):
        width = isqrt(isqrt(length**3))
        radius = isqrt(length + width - 1)
        probe_width = 6 * radius + 4
        assert probe_width <= width
        for start in (length, length + width - probe_width):
            rows = {}
            for a in reversed(range(length)):
                r = isqrt(start + 2 * radius - a) + 1
                y = a + r**2
                step = 2 * r + 1 if r % 2 else -(2 * r - 1)
                z = y + step
                assert start + 2 * radius + 1 <= y < start + 4 * radius + 3
                assert start <= z < start + probe_width
                assert abs(step) % 4 == 3
                common = [y - u**2 for u in range(1, radius + 1)
                          if 0 <= y - u**2 < length and square(z - y + u**2)]
                assert min(common) == a
                rows[a] = common
            original = [rng.randrange(-20, 21) for _ in range(length)]
            exact = {}
            noisy = {}
            error_multiplier = {}
            for a in reversed(range(length)):
                observation = sum(original[x] for x in rows[a])
                exact[a] = observation - sum(exact[x] for x in rows[a] if x != a)
                noisy[a] = observation + rng.choice((-1, 1)) - sum(
                    noisy[x] for x in rows[a] if x != a
                )
                error_multiplier[a] = 1 + sum(
                    error_multiplier[x] for x in rows[a] if x != a
                )
                assert exact[a] == original[a]
                assert abs(noisy[a] - original[a]) <= error_multiplier[a]
                assert error_multiplier[a]**4 <= 64**4 * (length - a)**3
                count += 1
    print(f"{count} legal probe rows verified with exact and perturbed signed weights")


if __name__ == "__main__":
    verify_prices()
    verify_probes()
