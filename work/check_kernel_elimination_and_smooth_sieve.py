"""Independent integer checks for smooth large-sieve witness reduction and kernel elimination."""

import math
from fractions import Fraction


def primes_up_to(n: int) -> list[int]:
    if n < 2:
        return []
    sieve = bytearray(b"\x01") * (n + 1)
    sieve[0] = sieve[1] = 0
    for p in range(2, math.isqrt(n) + 1):
        if sieve[p]:
            sieve[p * p : n + 1 : p] = b"\x00" * (((n - p * p) // p) + 1)
    return [i for i, v in enumerate(sieve) if v]


PRIMES = primes_up_to(1000)


def is_squarefree(n: int) -> bool:
    for p in PRIMES:
        if p * p > n:
            break
        if n % (p * p) == 0:
            return False
    return True


def smallest_prime_factor(n: int) -> int:
    for p in PRIMES:
        if p * p > n:
            return n
        if n % p == 0:
            return p
    return n


def is_qp_square(d: int, p: int) -> bool:
    assert d > 0
    v = 0
    while d % p == 0:
        d //= p
        v += 1
    if v % 2 == 1:
        return False
    if p == 2:
        return (d & 7) == 1
    return pow(d % p, (p - 1) // 2, p) == 1


def pseudosquare_kernels(n: int, y: int) -> list[int]:
    ps = [p for p in PRIMES if p <= y]
    out = []
    for c in range(2, n):
        if is_squarefree(c) and all(is_qp_square(c, p) for p in ps):
            out.append(c)
    return out


def euler_phi(n: int) -> int:
    res = n
    x = n
    for p in PRIMES:
        if p * p > x:
            break
        if x % p == 0:
            while x % p == 0:
                x //= p
            res -= res // p
    if x > 1:
        res -= res // x
    return res


def smooth_count(x: int, y: int) -> int:
    ps = [p for p in PRIMES if p <= y]
    vals = [1]
    for p in ps:
        nxt = []
        for v in vals:
            cur = v
            while cur <= x:
                nxt.append(cur)
                cur *= p
        vals = nxt
    return len(vals)


def max_independent_set_size(n: int, forbidden_gaps: set[int]) -> tuple[int, list[int]]:
    adj = [0] * n
    for i in range(n):
        mask = 0
        for d in forbidden_gaps:
            if i + d < n:
                mask |= 1 << (i + d)
            if i - d >= 0:
                mask |= 1 << (i - d)
        adj[i] = mask

    best_size = 0
    best_mask = 0

    def branch(cand: int, chosen: int, sz: int) -> None:
        nonlocal best_size, best_mask
        if sz + cand.bit_count() <= best_size:
            return
        if cand == 0:
            best_size = sz
            best_mask = chosen
            return
        lsb = cand & -cand
        v = lsb.bit_length() - 1
        branch(cand & ~lsb & ~adj[v], chosen | lsb, sz + 1)
        branch(cand & ~lsb, chosen, sz)

    branch((1 << n) - 1, 0, 0)
    return best_size, [i for i in range(n) if (best_mask >> i) & 1]


def check_smooth_sieve_and_witness_identity() -> int:
    checks = 0
    for n in (30, 50, 80, 120, 200, 300, 500):
        for y in (2, 3, 5, 7, 11, 13):
            rk = pseudosquare_kernels(n, y)
            for x in (n, n * n // 2, n * n + 1):
                psi = smooth_count(x, y)
                lhs = sum(Fraction(c, euler_phi(c)) * psi for c in rk)
                rhs = x - 1 + n * n
                assert lhs <= rhs, (n, y, x, lhs, rhs)
                checks += 1

    # Exact equality D(N) = F_{ {p <= Y} U T_Y(N) }(N) on [0, N)
    for n in (16, 25, 32, 40, 50):
        sq_gaps = {k * k for k in range(1, math.isqrt(n - 1) + 1)}
        dn, _ = max_independent_set_size(n, sq_gaps)
        for y in (2, 3, 5, 7):
            rk = pseudosquare_kernels(n, y)
            extra_primes = {smallest_prime_factor(c) for c in rk}
            prime_set = {p for p in PRIMES if p <= y} | extra_primes
            # Verify odd valuation on every c * w^2 < n
            for c in rk:
                q = smallest_prime_factor(c)
                w = 1
                while c * w * w < n:
                    val = 0
                    tmp = c * w * w
                    while tmp % q == 0:
                        tmp //= q
                        val += 1
                    assert val % 2 == 1
                    checks += 1
                    w += 1
            local_forb = {
                d for d in range(1, n) if all(is_qp_square(d, p) for p in prime_set)
            }
            assert local_forb == sq_gaps, (n, y, local_forb ^ sq_gaps)
            fn, _ = max_independent_set_size(n, local_forb)
            assert fn == dn
            checks += 1
    return checks


def check_kernel_elimination() -> int:
    checks = 0
    d_cache: dict[int, tuple[int, set[int]]] = {}
    for m in range(1, 18):
        sq = {k * k for k in range(1, math.isqrt(max(0, m - 1)) + 1)}
        dm, witness = max_independent_set_size(m, sq)
        d_cache[m] = (dm, set(witness))

    # Exhaustive subsets at small c * M and exact D(50)=14 optimizer tests
    for c in range(1, 7):
        for m in range(1, 5):
            if c * m > 12:
                continue
            dm, b_set = d_cache[m]
            total = c * m
            for mask in range(1 << total):
                a_pts = [x for x in range(total) if (mask >> x) & 1]
                best_sub = []
                shift_sum = 0
                for t in range(-(m - 1), m):
                    sub = [x for x in a_pts if (x // c) - t in b_set]
                    shift_sum += len(sub)
                    # Check c * k^2 avoidance
                    s_sub = set(sub)
                    for x in sub:
                        k = 1
                        while x + c * k * k < total:
                            assert (x + c * k * k) not in s_sub
                            k += 1
                    if len(sub) > len(best_sub):
                        best_sub = sub
                assert shift_sum == len(a_pts) * dm
                assert (2 * m - 1) * len(best_sub) >= len(a_pts) * dm
                if m == 1:
                    assert len(best_sub) == len(a_pts)
                checks += 1

    # Multi-kernel elimination on an actual D(50) = 14 optimizer
    _, opt50 = max_independent_set_size(50, {1, 4, 9, 16, 25, 36, 49})
    assert len(opt50) == 14
    rk2 = pseudosquare_kernels(50, 2)  # c === 1 (mod 8) squarefree < 50: [17, 33, 41]
    assert rk2 == [17, 33, 41]
    cur = list(opt50)
    num_prod = 1
    den_prod = 1
    for c in rk2:
        m = (50 + c - 1) // c
        dm, b_set = d_cache[m]
        best_sub = max(
            ([x for x in cur if (x // c) - t in b_set] for t in range(-(m - 1), m)),
            key=len,
        )
        cur = best_sub
        num_prod *= dm
        den_prod *= 2 * m - 1
        checks += 1
    assert den_prod * len(cur) >= len(opt50) * num_prod
    # Verify cur avoids both integer squares and all c * k^2 for c in [17, 33, 41]
    s_cur = set(cur)
    for x in cur:
        for y in cur:
            if x < y:
                d = y - x
                r = math.isqrt(d)
                assert r * r != d
                for c in rk2:
                    if d % c == 0:
                        q = d // c
                        rq = math.isqrt(q)
                        assert rq * rq != q
                checks += 1
    return checks


if __name__ == "__main__":
    c1 = check_smooth_sieve_and_witness_identity()
    c2 = check_kernel_elimination()
    print(f"PASS: smooth_sieve_checks={c1}, kernel_elimination_checks={c2}")
