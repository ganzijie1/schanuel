from fractions import Fraction
from math import log


def g(t: Fraction, n: int) -> Fraction:
    return sum(((-1) ** (l + 1) * t**l / l for l in range(1, n + 1)), Fraction(0))


# Exact Pluecker normalization for rational model centers B1=x*B0.
for x in (Fraction(1, 2), Fraction(1, 4), Fraction(3, 5)):
    b0 = Fraction(7, 3)
    b1 = x * b0
    for h in range(5):
        e0h, e0hp = b0**h, b0 ** (h + 1)
        e1h, e1hp = b1**h, b1 ** (h + 1)
        u = e0h * e1hp
        v = e0hp * e1h
        d = u - v
        assert d / v == x - 1

# The homogeneous kernel divided by V^N is exactly G_N(D/V).
for n in range(1, 12):
    d, v = Fraction(-3, 7), Fraction(4, 7)
    lam = sum(((-1) ** (l + 1) * d**l * v ** (n - l) / l for l in range(1, n + 1)), Fraction(0))
    assert lam / v**n == g(d / v, n)

# A sample relation log(4)-2log(2)=0 is approached by the algebraic
# normalized kernels at x1=1/4, x2=1/2.
errors = []
for n in range(1, 80):
    approx1 = -float(g(Fraction(-3, 4), n))
    approx2 = -float(g(Fraction(-1, 2), n))
    errors.append(abs(approx1 - 2 * approx2))
assert errors[-1] < 1e-8
assert errors[-1] < errors[9]
assert abs(log(4) - 2 * log(2)) < 1e-14

print("note2232 Pluecker ratio and homogeneous logarithm kernel verified")
