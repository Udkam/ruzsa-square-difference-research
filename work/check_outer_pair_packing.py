"""Check the transposed pair-packing inequality on actual old/exterior neighborhoods."""

from itertools import combinations
from math import isqrt

from check_wide_exchange_paths import conflict, maximum_independent


def check_sample(masks, k, d):
    n = len(masks)
    if n == 0:
        return False
    overlap = max(((u & v).bit_count() for u, v in combinations(masks, 2)), default=0)
    assert k * (d + (n-1)*overlap) >= n*d*d
    if d*d > k*overlap:
        assert n * (d*d-k*overlap) <= k*(d-overlap)
    return True


if __name__ == "__main__":
    checks = 0
    for length in range(4, 21):
        width = isqrt(isqrt(length**3))
        for old in maximum_independent(range(length), True):
            neighborhoods = [sum(1 << i for i, x in enumerate(old) if conflict(y, x))
                             for y in range(length, length+width)]
            for removed in range(1, 1 << len(old)):
                k = removed.bit_count()
                for d in range(1, min(k, 4)+1):
                    masks = [v for v in neighborhoods if v & ~removed == 0 and v.bit_count() >= d]
                    checks += check_sample(masks, k, d)
    old = (0, 6, 8, 11, 13, 18, 21, 23, 26, 28)
    new = (29, 49, 64)
    deleted = {0, 13, 28}
    assert maximum_independent(range(29)) == len(old)
    assert not any(conflict(x, y) for x, y in combinations(old, 2))
    assert [{x for x in old if conflict(y, x)} for y in new] == [{13, 28}, {0, 13}, {0, 28}]
    assert not any(conflict(x, y) for x, y in combinations(set(old)-deleted | set(new), 2))
    assert 3*(2+2*1) == 3*2**2
    print(f"{checks} nonempty finite packing cases passed; actual triangle has equality")
