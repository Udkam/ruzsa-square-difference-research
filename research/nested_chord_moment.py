"""Lower-bound a repacked interval moment using exact concavity chord weights."""

from fractions import Fraction
from math import floor, fsum

from verify_interval_repacking import SCALE, power_lower


class ChordMoment:
    def __init__(self, path, span, vertex_count):
        weights = {}
        total_count = 0
        with path.open(encoding="ascii") as stream:
            assert int(next(stream)) == span
            for row in stream:
                low, high, count, high_weight = map(int, row.split())
                assert 0 < low <= high <= span and count > 0
                assert 0 <= high_weight <= count * (high - low)
                a = Fraction(low, span)
                b = Fraction(high, span)
                right = Fraction(high_weight, high - low) if high > low else Fraction(0)
                for point, weight in ((a, count - right), (b, right)):
                    if weight:
                        weights[point] = weights.get(point, 0) + weight
                total_count += count
        assert total_count == vertex_count
        self.weights = list(weights.items())
        self.float_weights = [(float(point), float(weight)) for point, weight in self.weights]

    def estimate(self, power):
        return fsum(weight * x ** power for x, weight in self.float_weights)

    def lower(self, power):
        assert 0 <= power <= 1
        fixed_point_sum = sum(floor(weight * power_lower(x, power))
                              for x, weight in self.weights)
        return Fraction(fixed_point_sum, SCALE)
