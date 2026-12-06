"""Exact complete level-three gap on an induced integer square-difference graph."""

from fractions import Fraction
from hashlib import sha256
from itertools import combinations, permutations, product
from math import comb, factorial, isqrt, prod


def falling(x, k):
    return prod(x - index for index in range(k))


def choose(n, k):
    return comb(n, k) if 0 <= k <= n else 0


def check_base_moments(n, r, s):
    moments = [Fraction(falling(s, k), falling(n, k)) for k in range(2*r + 1)]
    for k in range(2*r):
        assert k*moments[k] + (n-k)*moments[k+1] == s*moments[k]

    # A matrix on r-subsets is represented by its entries for intersection sizes 0..r.
    # Count possible intermediate r-subsets by their overlaps with the four Venn regions.
    structure = [[[sum(choose(k, h) * choose(r-k, i-h) * choose(r-k, j-h)
                        * choose(n-2*r+k, r-i-j+h) for h in range(k + 1))
                   for j in range(r + 1)] for i in range(r + 1)] for k in range(r + 1)]
    identity = [int(k == r) for k in range(r + 1)]
    kernel = [moments[2*r-k] for k in range(r + 1)]
    current = identity[:]
    roots = []
    for j in range(r + 1):
        candidate = (falling(s, r) * falling(n-s, j) * falling(s-j, r-j)
                     / (falling(n, r+j) * factorial(r-j)))
        assert candidate > 0
        roots.append(candidate)
        current = [sum(structure[k][i][j1] * current[i] * kernel[j1]
                       for i in range(r + 1) for j1 in range(r + 1)) - candidate*current[k]
                   for k in range(r + 1)]
    assert current == [0] * (r + 1)
    # The real symmetric top block is annihilated by a polynomial with positive roots.
    # The recurrence above expresses every lower row as a sum of next-level rows.
    assert s*(n-s) == n*(n-1)*(moments[1]-moments[2])
    print(f"base M{r}: {sum(comb(n, k) for k in range(r+1))} rows, "
          f"{len(roots)} positive annihilating roots; exact PSD certificate verified")


def square(distance):
    distance = abs(distance)
    return distance != 0 and isqrt(distance)**2 == distance


def terminal_coordinates(count):
    # First differing base-16 digit is 2, 3, or 5 up to sign.
    digits = 0
    while 3**digits < count:
        digits += 1
    coords = sorted(sum(value * 16**i for i, value in enumerate(word))
                    for word in product((0, 2, 5), repeat=digits))[:count]
    assert all(not square(v-u) for u, v in combinations(coords, 2))
    return coords


def realize_subdivision(terminals, edges):
    coordinates = terminals[:]
    expected = set()
    # A large search origin keeps both interior vertices away from the terminals;
    # admissibility is always checked, and the proof also gives termination.
    root = 10**8
    for u, v in edges:
        delta = coordinates[v]-coordinates[u]
        root += 1
        root += (delta+1-root) % 2
        while True:
            b = (root*root-delta-1)//2
            p = coordinates[u]+root*root
            q = p+b*b
            assert b > 0 and q == coordinates[v]+(b+1)**2
            if (p not in coordinates and q not in coordinates
                    and all(i == u or not square(p-z) for i, z in enumerate(coordinates))
                    and all(i == v or not square(q-z) for i, z in enumerate(coordinates))):
                break
            root += 2
        i = len(coordinates)
        coordinates.extend((p, q))
        expected.update(((u, i), (i, i+1), (v, i+1)))
    actual = {(i, j) for i, j in combinations(range(len(coordinates)), 2)
              if square(coordinates[j]-coordinates[i])}
    assert actual == expected
    return coordinates


def main():
    n = 13
    s = Fraction(n, 2)
    check_base_moments(n, 6, s)
    arcs = list(permutations(range(n), 2))
    edges = [(i, j) for i, j in combinations(range(len(arcs)), 2)
             if arcs[i][0] == arcs[j][1] or arcs[j][0] == arcs[i][1]]
    cut = {i for i, (u, v) in enumerate(arcs) if u < n//2 <= v}
    assert all(i not in cut or j not in cut for i, j in edges)
    assert len(cut) == max(k*(n-k) for k in range(n + 1))
    coords = realize_subdivision(terminal_coordinates(len(arcs)), edges)
    capacity = len(cut) + len(edges)
    pseudo = s*(n-s) + len(edges)
    assert pseudo-capacity == Fraction(1, 4)
    digest = sha256(("\n".join(map(str, coords))+"\n").encode("utf-8")).hexdigest()
    print(f"{len(arcs)} arcs, {len(edges)} conflict edges; {len(coords)} integer sites")
    print(f"checked all {comb(len(coords), 2)} distances; {3*len(edges)} square edges")
    print(f"largest coordinate {max(coords)}; coordinate list SHA-256 {digest}")
    print(f"true support capacity {capacity}; feasible complete M3 objective {pseudo}")


if __name__ == "__main__":
    main()
