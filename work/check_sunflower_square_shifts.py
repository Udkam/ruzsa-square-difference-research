from itertools import combinations
from math import isqrt


def independent_sets(width, adjacent):
    families = [frozenset()]
    for point in range(width):
        extensions = [
            family | {point} for family in families if family.isdisjoint(adjacent[point])
        ]
        families.extend(extensions)
    return families


def subsets(points):
    items = sorted(points)
    for size in range(len(items) + 1):
        for subset in combinations(items, size):
            yield frozenset(subset)


def neighbours(points, adjacent):
    return frozenset().union(*(adjacent[point] for point in points))


def maximum_matching_size(left, right, adjacent):
    assigned = {}

    def augment(point, seen):
        for old_point in right & adjacent[point]:
            if old_point in seen:
                continue
            seen.add(old_point)
            if old_point not in assigned or augment(assigned[old_point], seen):
                assigned[old_point] = point
                return True
        return False

    return sum(augment(point, set()) for point in left)


def check_core(old, core, max_size, adjacent):
    outside_core = old - core
    width = len(adjacent)
    colors = []
    root_count = 0
    deficient_count = 0
    compatible_repairs = 0
    for root in range(1, isqrt(width - 1) + 1):
        for sign in (-1, 1):
            shifted = frozenset(point + sign * root**2 for point in core)
            if min(shifted) < 0 or max(shifted) >= width:
                continue
            root_count += 1
            assert shifted.isdisjoint(old)
            deficiency = len(core) - maximum_matching_size(shifted, outside_core, adjacent)
            if deficiency == 0:
                continue
            deficient_count += 1
            for witness in subsets(shifted):
                guards = neighbours(witness, adjacent) & outside_core
                if len(witness) - len(guards) == deficiency:
                    break
            else:
                raise AssertionError("no Hall witness for computed deficiency")
            shifted_neighbours = neighbours(shifted, adjacent)
            for color in colors:
                compatible = all(
                    shifted.isdisjoint(other_shift)
                    and shifted_neighbours.isdisjoint(other_shift)
                    and guards.isdisjoint(other_guards)
                    for other_shift, _, other_guards in color
                )
                if compatible:
                    color.append((shifted, witness, guards))
                    break
            else:
                colors.append([(shifted, witness, guards)])

    for color in colors:
        new_points = frozenset().union(*(witness for _, witness, _ in color))
        removed_guards = frozenset().union(*(guards for _, _, guards in color))
        repaired = (outside_core - removed_guards) | new_points
        deficiency_sum = sum(len(witness) - len(guards) for _, witness, guards in color)
        assert len(repaired) == len(old) - len(core) + deficiency_sum
        assert len(repaired) <= max_size
        assert all(adjacent[point].isdisjoint(repaired) for point in repaired)
        compatible_repairs += len(color) > 1
    return root_count, deficient_count, compatible_repairs


def main():
    root_checks = 0
    deficient_roots = 0
    simultaneous_repairs = 0
    for width in range(1, 17):
        squares = {root**2 for root in range(1, isqrt(width - 1) + 1)}
        adjacent = [
            frozenset(other for other in range(width) if abs(point - other) in squares)
            for point in range(width)
        ]
        families = independent_sets(width, adjacent)
        max_size = max(map(len, families))
        for old in families:
            if len(old) < max_size - 1:
                continue
            for core in subsets(old):
                if core:
                    roots, deficient, repairs = check_core(old, core, max_size, adjacent)
                    root_checks += roots
                    deficient_roots += deficient
                    simultaneous_repairs += repairs
        if width == 11:
            old = frozenset({0, 3, 5, 8, 10})
            shifted = frozenset({1, 6})
            assert max_size == len(old)
            assert maximum_matching_size(shifted, old - {0, 5}, adjacent) == 1
    print(f"{root_checks} legal signed shifts, {deficient_roots} deficient")
    print(f"{simultaneous_repairs} simultaneous repairs with multiple roots")


if __name__ == "__main__":
    main()
