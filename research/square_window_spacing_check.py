"""Check the two-window matching bounds by enumerating every left-hand set."""

from math import isqrt


def optimum(n: int, offsets: list[int]) -> int:
    # Once the left set is fixed, all unblocked right positions can be taken.
    neighbors = []
    for x in range(n):
        neighbors.append(sum(1 << (x + d) for d in offsets if 0 <= x + d < n))

    blocked = [0] * (1 << n)
    best = 0
    for mask in range(1, 1 << n):
        bit = mask & -mask
        blocked[mask] = blocked[mask ^ bit] | neighbors[bit.bit_length() - 1]
        best = max(best, min(mask.bit_count(), n - blocked[mask].bit_count()))
    return best


def main() -> None:
    total = isolated = 0
    for n in range(1, 12):
        for h in range(n, 2 * n * n + 1):
            offsets = [
                r * r - h
                for r in range(isqrt(h - n) + 1, isqrt(h + n - 1) + 1)
            ]
            observed = optimum(n, offsets)
            s = isqrt(h)
            period = 2 * s + 1
            u, shift = n % period, (s * s - h) % period
            unmatched = min(u, period - u, shift, period - shift)
            assert observed <= (n + unmatched) // 2, (n, h, observed)
            total += 1

            if all(b - a >= n for a, b in zip(offsets, offsets[1:])):
                edges = sum(n - abs(d) for d in offsets)
                assert observed == n - (edges + 1) // 2, (n, h, observed)
                isolated += 1

    print(f"Checked {total} upper bounds and {isolated} exact matching values.")


if __name__ == "__main__":
    main()
