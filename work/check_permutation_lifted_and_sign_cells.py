import cmath
import math
import random


def legendre(a: int, p: int) -> int:
    a %= p
    if a == 0:
        return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1


def v_p(n: int, p: int) -> int:
    assert n != 0
    n = abs(n)
    c = 0
    while n % p == 0:
        n //= p
        c += 1
    return c


def is_qp_square(d: int, p: int) -> bool:
    if d == 0:
        return False
    vp = v_p(d, p)
    if vp % 2 == 1:
        return False
    u = d // (p ** vp)
    if p == 2:
        return (u % 8) == 1
    return legendre(u, p) == 1


def perm_lift(p: int, pi: list[int], x: int) -> int:
    q, r = divmod(x, p)
    return pi[r] + p * q


def verify_perm_lift_identities() -> int:
    rng = random.Random(20261207)
    primes = [2, 3, 5, 7, 11, 13, 17]
    checks = 0
    for p in primes:
        for _ in range(8):
            pi = list(range(p))
            rng.shuffle(pi)
            for x in range(-45, 46):
                for y in range(x + 1, 46):
                    dz = perm_lift(p, pi, y) - perm_lift(p, pi, x)
                    d = y - x
                    assert dz != 0
                    assert v_p(dz, p) == v_p(d, p)
                    if d % p == 0:
                        assert dz == d
                    for k in range(1, 5):
                        pk = p ** k
                        assert ((dz % pk) == 0) == ((d % pk) == 0)
                    checks += 1
    return checks


def verify_full_capacity_local_packings() -> dict[int, int]:
    rng = random.Random(20261207)
    primes_1mod4 = [
        5, 13, 17, 29, 37, 41, 53, 61, 73, 89, 97, 101, 109, 113, 137, 149, 157, 173, 181, 193
    ]
    results = {}
    for r_bits in [5, 6]:
        N = 1 << r_bits  # 32 and 64
        # Find independent permutations on primes_1mod4 realizing ALL N points
        for attempt in range(200):
            perms = {}
            for p in primes_1mod4:
                pi = list(range(p))
                rng.shuffle(pi)
                perms[p] = pi
            all_ok = True
            max_cost_prod = 0
            for x in range(N):
                for y in range(x + 1, N):
                    # Shared binary bits of x/N and y/N
                    xor_val = x ^ y
                    shared_bits = r_bits - xor_val.bit_length()
                    assert (x >> (r_bits - shared_bits)) == (y >> (r_bits - shared_bits))
                    cost_prod = 1 << shared_bits
                    rejected_both_ways = False
                    for p in primes_1mod4:
                        dz = perm_lift(p, perms[p], y) - perm_lift(p, perms[p], x)
                        vp = v_p(dz, p)
                        cost_prod *= p ** vp
                        if vp == 0 and legendre(dz, p) == -1:
                            rejected_both_ways = True
                    assert cost_prod < N
                    max_cost_prod = max(max_cost_prod, cost_prod)
                    if not rejected_both_ways:
                        all_ok = False
                        break
                if not all_ok:
                    break
            if all_ok:
                # Verify exact Frostman box counts on prefix cylinders
                for j in range(r_bits + 1):
                    B = 1 << j
                    for p in primes_1mod4[:4]:
                        for h in [0, 1, 2]:
                            Q = p ** h
                            V = B * Q
                            cap = (N + V - 1) // V
                            counts = {}
                            for x in range(N):
                                t_bin = (B * x) // N
                                z_mod = perm_lift(p, perms[p], x) % Q if h > 0 else 0
                                key = (t_bin, z_mod)
                                counts[key] = counts.get(key, 0) + 1
                            assert max(counts.values()) <= cap
                results[N] = max_cost_prod
                break
        assert N in results, f"Failed to find full packing for N={N}"
    return results


def is_squarefree(n: int) -> bool:
    d = 2
    while d * d <= n:
        if n % (d * d) == 0:
            return False
        d += 1
    return True


def verify_pseudosquares_and_cliques() -> tuple[dict[int, int], dict[tuple[int, int], int]]:
    primes = [2, 3, 5, 7, 11, 13, 17, 19]
    limit = 60000
    first_pseudosquare = {}
    cur_primes = []
    for p in primes:
        cur_primes.append(p)
        found = None
        for c in range(2, limit):
            if not is_squarefree(c):
                continue
            if all(is_qp_square(c, q) for q in cur_primes):
                found = c
                break
        if found is not None:
            first_pseudosquare[p] = found

    assert first_pseudosquare[2] == 17
    assert first_pseudosquare[3] == 73
    assert first_pseudosquare[5] == 241
    assert first_pseudosquare[7] == 1009
    assert first_pseudosquare[11] == 2641
    assert first_pseudosquare[13] == 8089
    assert first_pseudosquare[17] == 18001
    assert first_pseudosquare[19] == 53881

    # Exact integer-square-free local-square clique numbers J_S^-(N)
    squares = {r * r for r in range(1, 100)}
    clique_sizes = {}
    for N in [40, 80]:
        for Y in [2, 3, 5, 7]:
            S = [p for p in primes if p <= Y]
            adj = [0] * N
            for x in range(N):
                mask = 0
                for y in range(x + 1, N):
                    d = y - x
                    if d not in squares and all(is_qp_square(d, p) for p in S):
                        mask |= (1 << y)
                adj[x] = mask

            best = 1
            def dfs(cand: int, depth: int):
                nonlocal best
                if depth > best:
                    best = depth
                if depth + cand.bit_count() <= best:
                    return
                while cand:
                    lsb = cand & -cand
                    v = lsb.bit_length() - 1
                    cand ^= lsb
                    dfs(cand & adj[v], depth + 1)
                    if depth + cand.bit_count() <= best:
                        break

            dfs((1 << N) - 1, 0)
            clique_sizes[(N, Y)] = best

    # Verify clique sizes collapse monotonically to 1 once L_Y >= N
    assert clique_sizes[(40, 2)] >= clique_sizes[(40, 3)] == 1
    assert clique_sizes[(80, 2)] >= clique_sizes[(80, 3)] >= clique_sizes[(80, 5)] == 1
    return first_pseudosquare, clique_sizes


def verify_gauss_and_sign_cell_certificates() -> tuple[int, list[tuple[int, float]]]:
    primes_1mod4 = [
        p for p in range(5, 2200)
        if p % 4 == 1 and all(p % d != 0 for d in range(2, int(math.isqrt(p)) + 1))
    ]
    gauss_checks = 0
    for p in primes_1mod4[:15]:
        # Verify Gauss sum G_{b/p} = chi_p(b)/sqrt(p) for all 1 <= b < p
        sq_p = math.sqrt(p)
        neg_b = [b for b in range(1, p) if legendre(b, p) == -1]
        assert len(neg_b) == (p - 1) // 2
        for b in range(1, p):
            g_val = sum(cmath.exp(2j * math.pi * b * (r * r) / p) for r in range(p)) / p
            expected = legendre(b, p) / sq_p
            assert abs(g_val.real - expected) < 1e-11 and abs(g_val.imag) < 1e-11
            gauss_checks += 1

        # Verify Phi_p^-(t) = (-1 - chi_p(t)*sqrt(p))/2 for p \nmid t
        for t in range(p):
            phi_val = sum(cmath.exp(2j * math.pi * b * t / p) for b in neg_b)
            assert abs(phi_val.imag) < 1e-11
            if t == 0:
                assert abs(phi_val.real - (p - 1) / 2) < 1e-11
            else:
                chi_t = legendre(t, p)
                target = (-1.0 - chi_t * sq_p) / 2.0
                assert abs(phi_val.real - target) < 1e-11
            gauss_checks += 1

    # Exact optimizer of D(50) = 14 from local-square-tests-above-a-moving-cutoff.md
    A0 = [1, 3, 6, 8, 11, 14, 16, 21, 35, 38, 40, 43, 45, 48]
    sqset = {r * r for r in range(1, 10)}
    assert all((y - x) not in sqset for i, x in enumerate(A0) for y in A0[i + 1 :])

    norm_decay = []
    for k in [1, 4, 16, 64, 128]:
        plist = primes_1mod4[5 : 5 + k]  # primes >= 53 > max(A0)=48 so zero divisibility loss!
        shifts = []
        for p in plist:
            # Choose shift a_p avoiding A0 mod p completely (since |A0|=14 < p)
            used = {y % p for y in A0}
            a_p = next(a for a in range(p) if a not in used)
            shifts.append(a_p)

        cells: dict[tuple[int, ...], list[int]] = {}
        for y in A0:
            sig = tuple(legendre(y - a_p, p) for p, a_p in zip(plist, shifts))
            assert 0 not in sig
            cells.setdefault(sig, []).append(y)

        assert sum(len(pts) for pts in cells.values()) == len(A0)
        max_budget = 0.0
        for sig, pts in cells.items():
            # Construct purely negative-Gauss polynomial F_sig(y)
            budget = 0.0
            coeffs = []
            for s_i, p, a_p in zip(sig, plist, shifts):
                sq_p = math.sqrt(p)
                neg_b = [b for b in range(1, p) if legendre(b, p) == -1]
                if s_i == -1:
                    c_amp = 2.0 / (k * (sq_p - 1.0))
                else:
                    c_amp = -2.0 / (k * (sq_p + 1.0))
                for b in neg_b:
                    c_theta = c_amp * cmath.exp(-2j * math.pi * b * a_p / p)
                    # Weight is (-Re G_{b/p})_+ = 1/sqrt(p)
                    budget += abs(c_theta) ** 2 * sq_p
                    coeffs.append((p, b, c_theta))
            max_budget = max(max_budget, budget)
            for y in pts:
                val = sum(c_th * cmath.exp(2j * math.pi * b * y / p) for p, b, c_th in coeffs)
                assert abs(val.imag) < 1e-11
                assert abs(val.real - 1.0) < 1e-11
        norm_decay.append((k, max_budget))

    return gauss_checks, norm_decay


if __name__ == "__main__":
    perm_checks = verify_perm_lift_identities()
    full_packings = verify_full_capacity_local_packings()
    first_psq, cliques = verify_pseudosquares_and_cliques()
    gauss_checks, norm_decay = verify_gauss_and_sign_cell_certificates()
    print(f"Verified {perm_checks:,} permLift valuation & cylinder-equivalence checks")
    print(f"Full-size permutation-lifted packings (H_S(log N) = N): max cost products = {full_packings}")
    print(f"First pseudosquares L_p: {first_psq}")
    print(f"Exact local-square clique numbers J_S^-(N): {cliques}")
    print(f"Verified {gauss_checks:,} exact prime Gauss & negative-real character checks")
    print("Sign-cell negative-Gauss certificate budgets (k, max_budget):",
          [(k, round(b, 4)) for k, b in norm_decay])
