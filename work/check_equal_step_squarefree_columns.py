"""Check exact squarefree-kernel columns against the true integer square graph."""

from math import isqrt

from check_local_exchange_packing import independent_masks


def kernel(n):
    result = 1
    for p in range(2, isqrt(n) + 1):
        parity = 0
        while n % p == 0:
            n //= p
            parity ^= 1
        if parity:
            result *= p
    return result*n


def maximum_column(step, size):
    masks = [0]
    for j in range(size):
        blockers = 0
        for i in range(j):
            distance = (j-i)*step
            if isqrt(distance)**2 == distance:
                blockers |= 1 << i
        masks += [mask | (1 << j) for mask in masks if not mask & blockers]
    return max(mask.bit_count() for mask in masks)


def main():
    d = {j:max(mask.bit_count() for mask in independent_masks(j)) for j in range(13)}
    differences = 0
    capacities = 0
    for step in range(1, 241):
        s = kernel(step)
        assert step % s == 0 and isqrt(step//s)**2 == step//s
        for h in range(1, 151):
            predicted = h % s == 0 and isqrt(h//s)**2 == h//s
            assert (isqrt(step*h)**2 == step*h) == predicted
            differences += 1
        for k in range(1, 13):
            expected = sum(d[1 + (k-1-r)//s] for r in range(min(s, k)))
            assert maximum_column(step, k) == expected
            capacities += 1
    print(f"{differences} actual gaps and {capacities} exact column capacities passed.")


if __name__ == "__main__":
    main()
