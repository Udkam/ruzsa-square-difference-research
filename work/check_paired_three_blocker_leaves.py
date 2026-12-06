"""Verify exact hosts, private pairs, and the false theta surplus."""

from check_first_square_capacity_increment import clique_search
from check_shared_blockers_in_square_leaf_coalitions import independent, positive_square_difference


PACKET_HOST = (0, 5, 10, 18, 20, 23, 28, 31, 33, 38, 50, 52, 55, 57, 60, 62)
PACKET_MATCHING = ((18, 0), (38, 20), (50, 23), (55, 28), (60, 33), (20, 18),
                   (23, 5), (28, 10), (5, 52), (33, 31), (0, 62), (52, 50),
                   (10, 57), (57, 55), (31, 38), (62, 60))

SHADOW_HOST = (0, 3, 5, 8, 10, 13, 15, 27, 32, 45, 47, 50, 53, 55, 58, 60)
SHADOW_MATCHING = ((0, 47), (3, 0), (5, 3), (32, 5), (10, 8), (8, 10),
                   (15, 13), (13, 15), (27, 50), (45, 27), (47, 45), (50, 32),
                   (58, 55), (55, 53), (53, 60), (60, 58))
SHADOW_TRIPLES = {
    7: {3, 8, 32},
    12: {3, 8, 13},
    17: {8, 13, 53},
    52: {3, 27, 53},
    62: {13, 53, 58},
}


def verify_matching(host, matching, shift):
    assert independent(host)
    assert len(matching) == len(host) == 16
    assert {x for x, _ in matching} == {y for _, y in matching} == set(host)
    leaves = {}
    for x, y in matching:
        if x == y + shift:
            continue
        assert positive_square_difference(x, y + shift)
        for candidate, sign, center in ((y + shift, 1, x), (x - shift, -1, y)):
            assert candidate not in host and candidate not in leaves
            assert sum(candidate - k * shift in host for k in (1, -1)) == 1
            leaves[candidate] = (sign, center)
    return leaves


def blockers(leaf, host):
    return {x for x in host if positive_square_difference(x, leaf)}


def check():
    _, _, extendable = clique_search(65)
    assert not extendable((1 << 65) - 1, 17)
    assert min(PACKET_HOST) == min(SHADOW_HOST) == 0
    assert max(PACKET_HOST) == 62 and max(SHADOW_HOST) == 60

    leaves = verify_matching(PACKET_HOST, PACKET_MATCHING, 2)
    assert leaves[16] == (-1, 0) and leaves[36] == (-1, 20)
    assert all(0 <= y < 63 for y in (16, 36)) and independent((16, 36))
    assert blockers(16, PACKET_HOST) == blockers(36, PACKET_HOST) == {0, 20, 52}

    leaves = verify_matching(SHADOW_HOST, SHADOW_MATCHING, 2)
    assert independent(SHADOW_TRIPLES)
    for y, expected in SHADOW_TRIPLES.items():
        assert leaves[y][0] == 1 and blockers(y, SHADOW_HOST) == expected

    paths = ((3, 13), (3, 8, 13), (3, 53, 13))
    pairs = [(x, y) for path in paths for x, y in zip(path, path[1:])]
    leaf_order = (12, 7, 17, 52, 62)
    assert all(set(pair) <= SHADOW_TRIPLES[leaf] for pair, leaf in zip(pairs, leaf_order))
    endpoints = {x for pair in pairs for x in pair}
    full = set().union(*SHADOW_TRIPLES.values())
    assert len(pairs) == 5 and len(endpoints) == 4 and len(full) == 7
    assert full - endpoints == {27, 32, 58}
    print("D(61)=D(63)=D(65)=16. Both h=2 matchings are perfect in labelled copies.")
    print("Private independent leaves 16 and 36 share all three actual blockers.")
    print("Five independent private leaves form a projected theta on four old labels and have seven actual blockers.")


if __name__ == "__main__":
    check()
