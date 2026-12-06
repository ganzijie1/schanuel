from fractions import Fraction
from itertools import product
from math import prod
import sympy as sp


def trunc_log(t: Fraction, n: int) -> Fraction:
    return sum(((-1) ** (ell + 1) * t**ell / ell for ell in range(1, n + 1)), Fraction(0))


# The sequences are injective because each consecutive difference is one
# nonzero Taylor term.
for t in (Fraction(-1, 2), Fraction(-2, 3)):
    vals = [trunc_log(t, n) for n in range(1, 12)]
    assert len(vals) == len(set(vals))

# Exact two-variable tensor Vandermonde factorization, including a common
# polynomial factor in each row.
xvals = [Fraction(1, 3), Fraction(2, 5), Fraction(4, 7)]
yvals = [Fraction(-1, 2), Fraction(-2, 3), Fraction(-3, 4)]
d = 2
rows = list(product(xvals, yvals))
cols = list(product(range(d + 1), repeat=2))


def polynomial(x, y):
    return 1 + x + 2 * y + x * y


matrix = sp.Matrix([
    [sp.Rational(polynomial(x, y).numerator, polynomial(x, y).denominator)
     * sp.Rational(x.numerator, x.denominator) ** a
     * sp.Rational(y.numerator, y.denominator) ** b for a, b in cols]
    for x, y in rows
])


def vdm(vals):
    return prod(
        (vals[j] - vals[i] for i in range(len(vals)) for j in range(i + 1, len(vals))),
        start=Fraction(1),
    )


rhs = prod((polynomial(x, y) for x, y in rows), start=Fraction(1))
rhs *= vdm(xvals) ** len(yvals) * vdm(yvals) ** len(xvals)
assert abs(matrix.det()) == abs(sp.Rational(rhs.numerator, rhs.denominator))

# Sum of the leading H-exponents in a q-point one-dimensional
# Vandermonde is binom(q, 2) H + O_q(1).
for q in range(2, 10):
    h = 100
    exponent = sum(h + a + 1 for a in range(q) for _b in range(a + 1, q))
    assert exponent - (q * (q - 1) // 2) * h == sum((a + 1) * (q - 1 - a) for a in range(q))

print("note2229 algebraic Cartesian packet and tensor Vandermonde factor verified")
