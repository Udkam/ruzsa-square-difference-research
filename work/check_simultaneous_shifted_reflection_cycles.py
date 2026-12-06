"""Check a four-center square cycle on a true exact interval host."""

from itertools import combinations

from check_canonical_extremizers_and_jump_prices import mask, square_conflict
from check_first_square_capacity_increment import clique_search
from check_record_middle_digit_roots import points


def compatible_as_conflict(old, reflected):
    return old == reflected or square_conflict(old, reflected)


def saturating_matching(host, reflected, required=None):
    matching = {}
    reserved_old = None
    reserved_new = None
    if required is not None:
        reserved_old, reserved_new = required
        assert reserved_old in host and reserved_new in reflected
        assert compatible_as_conflict(reserved_old, reserved_new)
        matching[reserved_old] = reserved_new

    def augment(target, visited):
        for old in host:
            if old == reserved_old or old in visited or not compatible_as_conflict(old, target):
                continue
            visited.add(old)
            if old not in matching or augment(matching[old], visited):
                matching[old] = target
                return True
        return False

    assert all(augment(target, set()) for target in reflected if target != reserved_new)
    assert set(matching.values()) == set(reflected)
    return matching


def check_fixture():
    width = 35
    _, cliques, exists = clique_search(width)
    whole = (1 << width) - 1
    assert not exists(whole, 12)
    templates = tuple(tuple(points(candidate)) for candidate in cliques(whole, 11))
    host = (0, 2, 5, 7, 10, 12, 15, 17, 20, 22, 34)
    assert mask(host) < (1 << width) and host in templates
    assert host == min(templates, key=lambda row: (sum(row), row))

    cycle = (5, 7, 12, 22)
    phases = (3, 1, 4, 2)
    roots = (5, 4, 2, 3)
    specified = ((5, 30), (7, 23), (22, 26), (5, 14))
    chosen = dict(zip(phases, specified))
    assert len(set(cycle)) == len(set(phases)) == len(set(roots)) == 4
    for i, (t, root, pair) in enumerate(zip(phases, roots, specified)):
        center = width - 1 + t
        x, reflected = pair
        assert set((x, center - reflected)) == {cycle[i], cycle[(i + 1) % 4]}
        assert reflected - x == root ** 2

    touched = {}
    matching_sizes = []
    for t in range(5):
        center = width - 1 + t
        reflected = tuple(center - x for x in host if 0 <= center - x < width)
        matching = saturating_matching(host, reflected, chosen.get(t))
        matching_sizes.append(len(matching))
        forward = [(x, y) for x, y in matching.items() if y - x >= 4
                   and x >= 5 and center - y >= 5 and x != center - y]
        if t in chosen:
            assert chosen[t] in forward
            forward.remove(chosen[t])
            forward.insert(0, chosen[t])
        selected = set()
        for x, y in forward:
            z = center - y
            if x in selected or z in selected:
                continue
            selected.update((x, z))
            edge = tuple(sorted((x, z)))
            assert edge not in touched
            touched[edge] = t

    for i, t in enumerate(phases):
        assert touched[tuple(sorted((cycle[i], cycle[(i + 1) % 4])))] == t
    assert phases[0] - phases[1] + phases[2] - phases[3] == sum(
        (-1) ** i * root ** 2 for i, root in enumerate(roots)
    )
    assert not any(square_conflict(x, y) for x, y in combinations(host, 2))
    return len(templates), matching_sizes, len(touched), phases, roots


if __name__ == "__main__":
    print("Exact hosts, saturated matching sizes, selected edges, cycle centers, cycle roots:", check_fixture())
