"""Check disjoint forced square edges under the actual signed move rule."""
from math import isqrt


def square_edge(a, b):
    d = abs(a - b)
    return d and isqrt(d) ** 2 == d


def check():
    length = 10**5
    width = isqrt(isqrt(length**3))
    digits = (0, 2, 5, 7, 10, 12, 15, 17, 20, 22)
    exterior = {length + 4 + 4 * (a + 25 * b) for a in digits for b in digits}
    assert max(exterior) < length + 4 + width and len(exterior) == 100
    assert not any(square_edge(a, b) for a in exterior for b in exterior)
    roots = range(190, 221)
    centers = {y - r * r for y in exterior for r in roots}
    assert all(length // 2 <= x <= 3 * length // 4 for x in centers)
    spectra = {}
    for c in range(13):
        selected = []
        for x in sorted(a for a in centers if a % 13 == c):
            if not any(square_edge(x, a) for a in selected):
                selected.append(x)
        spectra[c] = selected
    selected = max(spectra.values(), key=len)
    assert len(selected) >= len(exterior)
    old = {x + u for x in selected for u in (-6, 0, 2)}
    assert len(old) == 3 * len(selected)
    assert not any(square_edge(a, b) for a in old for b in old)
    options = {}
    for a in old:
        blocked = any(square_edge(a, y) for y in exterior)
        options[a] = {a - 2, a + 2} - old if blocked else {a}
    assert all(options[x] == {x - 2} and options[x - 6] == {x - 6}
               and options[x + 2] == {x + 2} for x in selected)
    forced = [(x - 2, x - 6) for x in selected]
    assert len({v for pair in forced for v in pair}) == 2 * len(selected)
    assert all(square_edge(a, b) for a, b in forced)
    print(f"L={length}, H={width}, outer={len(exterior)}, available_centers={len(centers)}, "
          f"old={len(old)}, disjoint_forced_edges={len(forced)}")


if __name__ == "__main__":
    check()
