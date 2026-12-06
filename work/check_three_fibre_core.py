"""Exact finite checks for weighted peeling and ordered character counts."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from math import isqrt, prod


def verify_peeling():
    count = 0
    for entries in product(range(3), repeat=6):
        grid = {(i//3, i % 3): value for i, value in enumerate(entries) if value}
        if not grid:
            continue
        row = Counter()
        col = Counter()
        for (i, j), value in grid.items():
            row[i] += value
            col[j] += value
        mass = sum(grid.values())
        maximum = max(*row.values(), *col.values())
        score = sum(value*row[i]*col[j] for (i, j), value in grid.items())
        d = Fraction(score, 4*mass*maximum)
        while grid:
            row = Counter()
            col = Counter()
            for (i, j), value in grid.items():
                row[i] += value
                col[j] += value
            thin_r = {i for i, total in row.items() if total < d}
            thin_c = {j for j, total in col.items() if total < d}
            if not thin_r and not thin_c:
                break
            grid = {(i, j): n for (i, j), n in grid.items()
                    if i not in thin_r and j not in thin_c}
        left = sum(grid.values())
        assert left >= Fraction(score, 2*maximum**2)
        light = d*d / (2*left)
        grid = {(i, j): n for (i, j), n in grid.items() if n >= light}
        for i, j in grid:
            assert sum(n for (u, _), n in grid.items() if u == i) >= d/2
            assert sum(n for (_, v), n in grid.items() if v == j) >= d/2
        assert sum(grid.values())*2 >= left
        count += 1
    return count


def chi(p, value):
    a = pow(value % p, (p-1)//2, p)
    return -1 if a == p-1 else a


def verify_character_counts():
    digits = [5*i + b for i in range(5) for b in (0, 2)]
    data = [a + 25*b for a in digits for b in digits]
    n = 0
    for q, r, h in ((3, 5, 7), (3, 7, 5), (5, 7, 11), (7, 11, 13)):
        row, col = defaultdict(list), defaultdict(list)
        for a in data:
            row[a % (q*q)].append(a)
            col[a % (r*r)].append(a)
        for x in data:
            counts = Counter()
            separable = Counter()
            for y in row[x % (q*q)]:
                for z in col[x % (r*r)]:
                    distance = abs(y-z)
                    signs = tuple(chi(p, distance) for p in (q, r, h))
                    counts[signs] += 1
                    direction = 1 if z >= y else -1
                    separate = (chi(q, direction*(z-x)),
                                chi(r, direction*(x-y)),
                                chi(h, direction*(z-y)))
                    separable[separate] += 1
            assert counts == separable
            for pattern in product((-1, 1), repeat=3):
                # Check the sign expansion with its exact zero-residue correction.
                expanded = sum(mult*prod(1 + s*t - int(t == 0)
                                         for s, t in zip(pattern, signs))
                               for signs, mult in separable.items())
                assert expanded == 8*counts[pattern]
                n += 1
    return n


def verify_residue_preserving_square_shift():
    q, r, length = 3, 7, 250_000
    modulus = (q*r)**2
    digits = [5*i + b for i in range(5) for b in (0, 2)]
    points = sorted(a+25*b+625*c for a, b, c in product(digits, repeat=3))[::4]
    roots = {}
    for root in range(modulus):
        roots.setdefault(root*root % modulus, root)
    votes = defaultdict(list)
    for i, a in enumerate(points):
        for b in points[i+1:]:
            gap = b-a
            assert isqrt(gap)**2 != gap
            if chi(q, gap) != 1 or chi(r, gap) != 1:
                continue
            low = isqrt(gap)+1
            w = low+(roots[gap % modulus]-low) % modulus
            shift = w*w-gap
            assert 0 < shift <= 3*modulus*isqrt(length) and shift % modulus == 0
            votes[shift].append((a, b+shift))
    shift, edges = max(votes.items(), key=lambda item: len(item[1]))
    assert Counter(x % modulus for x in points) == Counter((x+shift) % modulus for x in points)
    used = set()
    matches = []
    for a, b in edges:
        if a not in used and b not in used:
            assert a < b and isqrt(b-a)**2 == b-a
            matches.append((a, b))
            used.update((a, b))
    assert len(used) == 2*len(matches) and len(matches) >= 3
    return len(points), shift, len(edges), len(matches)


def verify_shift_degree_second_moment():
    length, modulus = 250_000, (3 * 7)**2
    root_scale = isqrt(length)
    shift_count = 4 * root_scale
    shift_bound = modulus * shift_count
    digits = [5 * i + b for i in range(5) for b in (0, 2)]
    points = sorted(a + 25*b + 625*c for a, b, c in product(digits, repeat=3))[::2]
    assert len(points) >= root_scale
    max_root = isqrt(shift_bound + points[-1] - points[0])
    square_classes = defaultdict(list)
    for root in range(1, max_root + 1):
        square_classes[root**2 % modulus].append(root**2)
    shifts = defaultdict(list)
    admissible_pairs = 0
    differences = Counter()
    for i, x in enumerate(points):
        for y in points[i + 1:]:
            gap = y - x
            assert isqrt(gap)**2 != gap
            differences[gap] += 1
            if chi(3, gap) == chi(7, gap) == 1:
                admissible_pairs += 1
                assert any(gap < square <= gap + shift_bound
                           for square in square_classes[gap % modulus])
            for square in square_classes[gap % modulus]:
                shift = square - gap
                if 0 < shift <= shift_bound:
                    shifts[shift].append((x, y))
    assert all(h % modulus == 0 for h in shifts)

    square_fibre_capacity = 0
    fibres = defaultdict(list)
    for point in points:
        fibres[point % modulus].append(point // modulus)
    for fibre in fibres.values():
        begin = 0
        for end, position in enumerate(fibre):
            while position - fibre[begin] >= shift_count:
                begin += 1
            square_fibre_capacity = max(square_fibre_capacity, end - begin + 1)

    def factor_count(difference):
        return sum(1 for factor in range(1, isqrt(difference) + 1)
                   if difference % factor == 0)

    rational_scores = {}
    total_edges = total_degrees_squared = 0
    for h, edges in shifts.items():
        left = Counter(x for x, _ in edges)
        right = Counter(y for _, y in edges)
        squared = sum(d*d for d in left.values()) + sum(d*d for d in right.values())
        total_degrees_squared += squared
        total_edges += len(edges)
        rational_scores[h] = Fraction(len(edges)**2, squared)
    assert total_edges >= admissible_pairs > 0
    factor_bound = sum(mult * factor_count(d) for d, mult in differences.items())
    assert total_degrees_squared <= (
        2 * square_fibre_capacity * (2 * factor_bound + len(points) * max_root)
    )
    h = max(rational_scores, key=rational_scores.get)
    assert rational_scores[h] >= Fraction(
        total_edges**2, shift_count * total_degrees_squared
    )
    high_scores = {
        shift for shift, score in rational_scores.items()
        if score >= Fraction(admissible_pairs**2, 4 * shift_count * total_degrees_squared)
    }
    assert 2 * sum(len(shifts[shift]) for shift in high_scores) >= admissible_pairs
    assert len(high_scores) >= Fraction(
        admissible_pairs**2, 4 * len(points) * total_degrees_squared
    )
    occupied = set()
    physical = 0
    for x, y in shifts[h]:
        if x not in occupied and y+h not in occupied:
            assert isqrt(y+h-x)**2 == y+h-x
            occupied.update((x, y+h))
            physical += 1
    assert 6 * physical >= rational_scores[h]
    assert Counter(x % modulus for x in points) == Counter((x+h) % modulus for x in points)
    return len(shifts), total_edges, total_degrees_squared, physical


if __name__ == "__main__":
    print("weighted grids checked:", verify_peeling())
    print("signed CRT families, centre and orientation checks:", verify_character_counts())
    print("true points, common shift, true edges, physical matching:",
          verify_residue_preserving_square_shift())
    print("live shifts, total edge incidences, degree-square sum, physical matching:",
          verify_shift_degree_second_moment())
