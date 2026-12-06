from math import log
from fractions import Fraction
import sympy as sp


def F(t):
    return 0.0 if t == 0 else 0.5 * t * t * log(t) - 0.75 * t * t


def integral_constant(lam):
    return F(lam + 2) - 2 * F(lam + 1) + F(lam)


# Check the closed double-integral formula numerically.
x, y = sp.symbols("x y", positive=True)
for lam in (0, Fraction(1, 2), 1, 3):
    if lam == 0:
        exact = 2 * log(2) - 1.5
    else:
        exact = float(sp.integrate(sp.log(sp.Rational(lam.numerator, lam.denominator) + x + y),
                                   (x, 0, 1), (y, 0, 1))) if isinstance(lam, Fraction) else float(
            sp.integrate(sp.log(lam + x + y), (x, 0, 1), (y, 0, 1)))
    assert abs(integral_constant(float(lam)) - exact) < 1e-9

# Direct cleared rational Hilbert determinants are nonzero integers.
for q in (2, 3, 5):
    for n in range(1, 5):
        for r in range(1, 5):
            L = sp.ilcm(*range(1, n + 2 * r + 1))
            matrix = sp.Matrix([
                [sp.Integer(q) ** (n + r + j) * L
                 * sp.Rational(1, q ** (n + i + j + 1) * (n + i + j + 1))
                 for j in range(r)] for i in range(r)
            ])
            assert all(value.q == 1 for value in matrix)
            assert matrix.det() != 0
            assert abs(int(matrix.det())) >= 1

print("note2244 Hilbert asymptotic constant and standalone integrality repayment verified")
