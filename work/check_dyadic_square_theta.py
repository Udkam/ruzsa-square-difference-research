"""Exact Q(sqrt(2)) certificates and a separate numerical DFT on actual edges."""

from fractions import Fraction
from math import cos, pi, sqrt


class Number:
    def __init__(self, a=0, b=0):
        self.a, self.b = Fraction(a), Fraction(b)

    def __add__(self, other):
        return Number(self.a + other.a, self.b + other.b)

    def __sub__(self, other):
        return Number(self.a - other.a, self.b - other.b)

    def __mul__(self, other):
        return Number(self.a*other.a + 2*self.b*other.b, self.a*other.b + self.b*other.a)

    def __truediv__(self, other):
        den = other.a**2 - 2*other.b**2
        num = self*Number(other.a, -other.b)
        return Number(num.a/den, num.b/den)

    def __eq__(self, other):
        return self.a == other.a and self.b == other.b

    def positive(self):
        if self.a >= 0 and self.b >= 0:
            return self.a + self.b > 0
        if self.a <= 0 and self.b <= 0:
            return False
        return (self.a**2 > 2*self.b**2) if self.a > 0 else (self.a**2 < 2*self.b**2)

    def approx(self):
        return float(self.a) + sqrt(2)*float(self.b)


zero, one, two, root = Number(), Number(1), Number(2), Number(0, 1)


def check(e):
    ratios = [one]
    for _ in range(1, e):
        ratios.append((root-ratios[-1])/(root+ratios[-1]))
    total = one
    masses = []
    for ratio in reversed(ratios):
        mass = total*ratio
        assert mass.positive()
        total = total+mass
        masses.append(mass)
    dual = list(reversed(masses))
    for k in range(e):
        next_mass = masses[k+1] if k+1 < e else zero
        prev_dual = dual[k-1] if k else zero
        assert masses[k] + next_mass/root - sum(masses[:k], zero) == one
        assert dual[k] + prev_dual/root - sum(dual[k+1:], zero) == one
    theta = Number(4**e)/total
    if e <= 5:
        m = 4**e
        edges = {s*x*x % m for x in range(m) for s in [-1, 1]} - {0}
        shells = [[] for _ in range(e)]
        for d in edges:
            val = (d & -d).bit_length()-1
            assert val % 2 == 0
            shells[e-1-val//2].append(d)
        for xi in range(m):
            direct = 1 + sum(z.approx()*sum(cos(2*pi*xi*d/m) for d in ds)/len(ds)
                             for z, ds in zip(masses, shells))
            if xi == 0:
                predicted = total.approx()
            else:
                v = (xi & -xi).bit_length()-1
                k = (v+1)//2
                if v % 2 == 0:
                    predicted = sum(masses[:k], one).approx()
                else:
                    predicted = (sum(masses[:k-1], one)-masses[k-1]).approx()
                    if k < e:
                        predicted += cos(pi*(xi >> v)/4)*masses[k].approx()
            assert direct > -1e-9 and abs(direct-predicted) < 1e-9
    return theta


if __name__ == "__main__":
    theta = [one] + [check(e) for e in range(1, 17)]
    for i in range(15):
        assert theta[i+2] == (two-root)*theta[i+1] + Number(4)*root*theta[i]
    print("exact primal/dual depths 1..16; exact recurrences 0..14; direct DFT depths 1..5")
    print("theta for e=0..5:", [round(t.approx(), 9) for t in theta[:6]])
