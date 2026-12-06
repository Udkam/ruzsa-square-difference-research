"""Direct Fourier verification on finite prime words and physical CRT samples."""

from cmath import exp
from itertools import product
from math import atan, pi, prod, sqrt


def close(a, b):
    assert abs(a - b) < 1e-8 * max(1, abs(b)), (a, b)


def local(p, h, t):
    d = sqrt(p)
    words = list(product(range(p), repeat=h))
    squares = {x * x % p for x in range(1, p)}
    data = []
    rows = []
    for s in (t, -t):
        R = (1 + d * s) / (1 + s / d)
        rows.append(R)
        weights = [(p - 1) * s / (d + s) * R ** (h - 1 - j) for j in range(h)]
        table = {}
        for w in words:
            j = next((j for j, x in enumerate(w) if x != 0), h)
            if j == h:
                table[w] = 1
            elif w[j] in squares:
                table[w] = weights[j] / (len(squares) * p ** (h - 1 - j))
        spectrum = [sum(c * exp(2j * pi * sum(x * y for x, y in zip(w, f)) / p)
                        for w, c in table.items()) for f in words]
        data.append(spectrum)
        close(spectrum[0], R ** h)
    lam = (d - t) / (d + t)
    for k, w in enumerate(words):
        j = max((j for j, x in enumerate(w) if x), default=-1)
        ratio = (rows[1] / rows[0]) ** (h - 1 - j)
        if j == -1:
            ratio *= lam
        assert abs(ratio) <= 1 + 1e-12
        close(lam * data[1][k], ratio * data[0][k].conjugate())
    return words, data[0], [lam * z for z in data[1]], lam


def check_product(axes, t):
    assert len(axes) * atan(t) < pi / 2 + 1e-12
    factors = [local(p, h, t) for p, h in axes]
    n = prod(len(f[0]) for f in factors)
    diag = 1 - prod(f[3] for f in factors)
    least = float("inf")
    trace = 0
    for freq in product(*(range(len(f[0])) for f in factors)):
        eigen = (prod(f[1][k] for f, k in zip(factors, freq)) -
                 prod(f[2][k] for f, k in zip(factors, freq))).real
        least = min(least, eigen)
        trace += eigen
    assert least >= -1e-8
    close(trace, n * diag)
    return n


def integer_support():
    # Sample all pairs of compressed words for mixed depths on m=3^4*7^2.
    # Odd digits are fixed to zero in both finite factors.
    axes = ((3, 2), (7, 1))
    models = []
    for p, h in axes:
        words = list(product(range(p), repeat=h))
        square_units = {x * x % p for x in range(1, p)}
        allowed = []
        for a in words:
            row = []
            for b in words:
                delta = next(((y - x) % p for x, y in zip(a, b) if x != y), 0)
                row.append(delta == 0 or delta in square_units)
            allowed.append(row)
        modulus = p ** (2 * h)
        digits = [sum(x * p ** (2 * j) for j, x in enumerate(w)) for w in words]
        models.append((modulus, digits, allowed))
    m, n = (q[0] for q in models)
    physical = [((a * n * pow(n, -1, m) + b * m * pow(m, -1, n)) % (m * n), i, j)
                for i, a in enumerate(models[0][1])
                for j, b in enumerate(models[1][1])]
    squares = {x * x % (m * n) for x in range(m * n)}
    for x, i, j in physical:
        for y, k, l in physical:
            assert (((y - x) % (m * n) in squares) ==
                    (models[0][2][i][k] and models[1][2][j][l]))
    return len(physical) ** 2


if __name__ == "__main__":
    tests = [(((3, 2), (7, 1)), 1), (((3, 1), (7, 1)), 1),
             (((3, 1), (7, 2), (11, 2)), 1 / sqrt(3)),
             (((3, 2), (7, 1), (11, 1)), 0.2)]
    total = sum(check_product(a, t) for a, t in tests)
    print(f"{total} tensor eigenvalues, all local conjugation identities and all traces agree.")
    print(f"{integer_support()} ordered true CRT pairs match the directed word tests.")
