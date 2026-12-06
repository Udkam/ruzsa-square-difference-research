"""Check tree gluing, hierarchical activation and a true three-window obstruction."""

from collections import Counter, defaultdict
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations, permutations, product

from check_first_square_capacity_increment import clique_search
from check_joint_fractional_replacement_couplings import (
    collision,
    greedy_coupling,
    old_neighbors,
    threshold_bins,
)
from check_record_middle_digit_roots import capacities_from_ends, square_edges


def choose(templates, fractions, state):
    return tuple(v for i, threshold in enumerate(state) if threshold is not None
                 for v in templates[i] if threshold < fractions[v])


def active(state, peaks):
    return any(u is not None and u < peaks[i] for i, u in enumerate(state))


def match_atoms(child, endpoint, edge, coordinate, peaks):
    weights = child.copy()
    assigned = defaultdict(list)
    order = sorted(edge.atoms, key=lambda pair: pair[0] < peaks[edge.first] or pair[1] < peaks[edge.second])
    for e in order:
        demand = edge.atoms[e]
        allowed_activity = e[0] < peaks[edge.first] or e[1] < peaks[edge.second]
        for state, supply in weights.items():
            if state[endpoint] != e[coordinate] or (not allowed_activity and active(state, peaks)):
                continue
            given = min(supply, demand)
            if given:
                assigned[e].append((state, given))
                weights[state] -= given
                demand -= given
            if not demand:
                break
        assert not demand
    assert not any(weights.values())
    return assigned


@dataclass(frozen=True)
class EdgeLaw:
    first: int
    second: int
    atoms: dict[tuple[Fraction, Fraction], Fraction]

    def width(self, peaks):
        return sum(mass for (u, v), mass in self.atoms.items() if u < peaks[self.first] or v < peaks[self.second])


def merge_tree(templates, fractions, edges):
    length = len(templates)
    peaks = [max(fractions[v] for v in block) for block in templates]
    groups = {}
    for i, block in enumerate(templates):
        groups[frozenset((i,))] = {
            tuple(u if j == i else None for j in range(length)): hi-u
            for u, hi in threshold_bins(block, fractions)
        }
    laws = [EdgeLaw(i, j, {(u, v): mass for u, v, mass in greedy_coupling(templates[i], templates[j], fractions)})
            for i, j in edges]
    for law in sorted(laws, key=lambda edge: edge.width(peaks)):
        a = next(group for group in groups if law.first in group)
        b = next(group for group in groups if law.second in group)
        assert a != b
        left = match_atoms(groups.pop(a), law.first, law, 0, peaks)
        right = match_atoms(groups.pop(b), law.second, law, 1, peaks)
        combined = defaultdict(Fraction)
        for pair, mass in law.atoms.items():
            for (x, wx), (y, wy) in product(left[pair], right[pair]):
                state = tuple(u if u is not None else v for u, v in zip(x, y, strict=True))
                combined[state] += wx * wy / mass
        assert sum(prob for state, prob in combined.items() if active(state, peaks)) == law.width(peaks)
        groups[a | b] = combined
    assert len(groups) == 1
    return next(iter(groups.values())), laws, peaks


def assert_connected_optima(templates, fractions, edges, distribution, laws, peaks):
    assert sum(distribution.values()) == 1
    for state in distribution:
        assert not square_edges(sorted(choose(templates, fractions, state)))
    for law in laws:
        marginal = Counter()
        for state, mass in distribution.items():
            marginal[state[law.first], state[law.second]] += mass
        assert marginal == law.atoms
    for count in range(1, len(templates)+1):
        for subset in combinations(range(len(templates)), count):
            internal = [(i, j) for i, j in edges if i in subset and j in subset]
            if len(internal) != len(subset)-1:
                continue
            expense = sum(mass for state, mass in distribution.items()
                          if any(state[i] < peaks[i] for i in subset))
            lower = max([peaks[i] for i in subset]
                        + [law.width(peaks) for law in laws if (law.first, law.second) in internal])
            assert expense == lower


def check_positive_path(old):
    templates = ((9,), (10, 18), (11,), (12,))
    fractions = {9: Fraction(1, 2), 10: Fraction(1, 10), 18: Fraction(1, 5),
                 11: Fraction(1, 10), 12: Fraction(1, 2)}
    edges = [(i, j) for i, j in combinations(range(len(templates)), 2)
             if any(collision(x, y) for x in templates[i] for y in templates[j])]
    assert edges == [(0, 1), (1, 2), (2, 3)]
    assert 2 in old and old_neighbors((2,), (18, 11)) == {2} and not collision(2, 10)
    distribution, laws, peaks = merge_tree(templates, fractions, edges)
    assert_connected_optima(templates, fractions, edges, distribution, laws, peaks)
    assert sum(mass for state, mass in distribution.items() if active(state, peaks)) == Fraction(7, 10)
    assert sum(mass for state, mass in distribution.items()
               if old_neighbors((2,), choose(templates, fractions, state))) == Fraction(1, 5)


def check_true_counterexample(old):
    templates = ((3,), (4,), (6, 12))
    windows = ((0, 11), (1, 12), (2, 13))
    assert all(lo <= v < hi for template, (lo, hi) in zip(templates, windows, strict=True) for v in template)
    proposed = sum(templates, ())
    assert square_edges(sorted(proposed)) == {(3, 4, 1), (3, 12, 3)}
    assert old_neighbors(proposed, (2,)) == {3, 6} and old_neighbors(proposed, (5,)) == {4, 6}
    assert 2 in old and 5 in old
    shares = {3: 2, 4: 2, 6: 2, 12: 1}
    outcomes = set()
    for order_c, order_d in product(permutations(range(4)), repeat=2):
        total = [0, 0]
        for a, b, c in zip(range(4), order_c, order_d, strict=True):
            thresholds = (a, b, c, c)
            selected = [point for point, threshold in zip(proposed, thresholds, strict=True)
                        if threshold < shares[point]]
            if square_edges(sorted(selected)):
                break
            for i, old_point in enumerate((2, 5)):
                total[i] += bool(old_neighbors((old_point,), selected))
        else:
            outcomes.add(tuple(total))
    assert outcomes == {(3, 3), (4, 2)}
    templates_distribution, laws, peaks = merge_tree(templates, {x: Fraction(k, 4) for x, k in shares.items()},
                                                    [(0, 1), (0, 2)])
    assert_connected_optima(templates, {x: Fraction(k, 4) for x, k in shares.items()},
                            [(0, 1), (0, 2)], templates_distribution, laws, peaks)


def check_connected_contact_counterexample(old):
    vertices = (1, 3, 4, 6, 12)
    assert square_edges(vertices) == {(3, 4, 1), (3, 12, 3)}
    assert 2 in old and 5 in old
    assert old_neighbors(vertices, (2,)) == {1, 3, 6}
    assert old_neighbors(vertices, (5,)) == {1, 4, 6}
    one = {0}
    three = set(range(4))
    four = set(range(4, 8))
    outcomes = set()
    for chosen in combinations(range(8), 4):
        six = set(chosen)
        if len(six & four) < 2:
            continue
        # The two atoms of E_12 can be chosen in E_6 ∩ E_4.
        outcomes.add((len(one | three | six), len(one | four | six)))
    assert min(x for x, _ in outcomes) == 6
    assert min(y for _, y in outcomes) == 5
    assert min(x+y for x, y in outcomes) == 12


if __name__ == "__main__":
    n = 66
    adj, _, extendable = clique_search(n)
    D = capacities_from_ends(n, adj, extendable)
    old = (0, 2, 5, 8, 13, 26, 31, 43, 45, 48, 50, 53, 55, 58, 60, 63, 65)
    assert D[n] == len(old) == 17 and not square_edges(old)
    assert all(D[n]**3*u > D[u]**3*n for u in range(1, n))
    check_positive_path(old)
    check_true_counterexample(old)
    check_connected_contact_counterexample(old)
    print("I66 four-template path: all connected activation minima attained; whole union = 7/10.")
    print("I66 three-template tree: exact quarter-state endpoints (3/4,3/4) and (1,1/2).")
    print("Connected old contacts at nonmaximum thresholds: joint minimum 3/2 vs individual sum 11/8.")
