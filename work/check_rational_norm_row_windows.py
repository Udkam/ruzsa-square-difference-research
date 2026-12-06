"""Exact checks for the rational-norm description of the union over natural roots."""
from math import isqrt


def nonnegative(a,b):
    """Sign of a + b sqrt(2) via integer comparisons."""
    if a >= 0 and b >= 0:
        return True
    if a < 0 and b < 0:
        return False
    return a*a >= 2*b*b if a >= 0 else 2*b*b >= a*a


def verify_unit_mesh():
    m = 119
    mesh = []
    for b in range(2*m+1):
        a = isqrt(m*m+2*b*b)
        if a*a == m*m+2*b*b:
            mesh.append((a,b))
    assert mesh[0] == (m,0) and mesh[-1] == (3*m,2*m)
    for (a,b),(c,d) in zip(mesh,mesh[1:]):
        assert nonnegative(4*a-3*c,4*b-3*d)
    return mesh


def rational_norm_two(d):
    u = abs(d)
    assert u > 0
    p = 2
    while p*p <= u:
        e = 0
        while u % p == 0:
            e += 1
            u //= p
        if p%8 in (3,5) and e%2:
            return False
        p += 1
    return u%8 not in (3,5)


def root_union(n, m):
    z = n*m*m
    values = set()
    root_counts = {}
    for q in range(isqrt(z-1)+1,isqrt(2*z)+1):
        center = 2*q*q
        for r in range(isqrt(center-z-1)+1,isqrt(center+z)+1):
            u = r*r-center
            if u and u%(m*m)==0:
                d = u//(m*m)
                values.add(d)
                root_counts[d] = root_counts.get(d,0)+1
    assert all(0 < abs(d) <= n for d in values)
    return values,root_counts


if __name__ == "__main__":
    mesh = verify_unit_mesh()
    for n in (1,2,7,25,64,150,256):
        predicted = {d for d in range(-n,n+1) if d and rational_norm_two(d)}
        actual,roots = root_union(n,119)
        assert predicted == actual
        print(f"N={n}: {len(actual)} signed differences, "
              f"every represented difference has at least {min(roots.values())} roots")
    # Integral, rational and absolute-value obstructions have different signs.
    assert 3**2-34 == -(5**2)
    assert all((r*r-2*q*q+3)%9 for q in range(9) for r in range(9))
    print(f"verified {len(mesh)} exact mesh representatives including both endpoints")
