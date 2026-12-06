from fractions import Fraction
from math import factorial
import sympy as sp


def g(rho, n):
    return sum((rho**l / l for l in range(1, n + 1)), Fraction(0))


def a(rho, k):
    return rho ** (k + 1) / (k + 1)


for rho in (Fraction(1, 3), Fraction(1, 2), Fraction(3, 4)):
    for n in range(1, 6):
        for r in range(1, 6):
            matrix = sp.Matrix([
                [sp.Rational(a(rho, n + i + j).numerator,
                             a(rho, n + i + j).denominator)
                 for j in range(r)] for i in range(r)
            ])
            numerator = sp.Integer(1)
            for j in range(1, r):
                numerator *= factorial(j) ** 2
            denominator = sp.Integer(1)
            for i in range(r):
                for j in range(r):
                    denominator *= n + i + j + 1
            expected = sp.Rational(rho.numerator, rho.denominator) ** (r * (n + r))
            expected *= numerator / denominator
            assert sp.simplify(matrix.det() - expected) == 0
            assert matrix.det() > 0

# Integral row differences turn the truncation Hankel matrix into one
# border above the moment block.
rho = Fraction(2, 5)
n, m = 3, 5
G = sp.Matrix([
    [sp.Rational(g(rho, n + i + j).numerator,
                 g(rho, n + i + j).denominator)
     for j in range(m)] for i in range(m)
])
T = sp.eye(m)
for i in range(m - 1, 0, -1):
    T[i, i - 1] = -1
R = T * G
assert T.det() == 1
for i in range(1, m):
    for j in range(m):
        expected = a(rho, n + i - 1 + j)
        assert R[i, j] == sp.Rational(expected.numerator, expected.denominator)

print("note2243 generalized Kummer Cayley-Hilbert Hankel core verified")
