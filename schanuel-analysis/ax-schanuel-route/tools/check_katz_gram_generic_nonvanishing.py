"""Checks generic binomial-Gram nonvanishing and the normalization warning."""
import sympy as sp


for r in range(1, 13):
    V = sp.Matrix([[sp.binomial(a, i) for i in range(r)] for a in range(r)])
    assert V.det() == 1
    G = V.T * V
    assert G.det() == 1

# A positive two-atom moment sequence can change sign after a nonseparable
# antidiagonal normalization, so raw positivity is not invariant.
m0, m1, m2 = 2, 3, 5  # positive Hankel determinant 2*5-3^2=1
assert m0*m2 - m1*m1 > 0
weights = (sp.Rational(1, 1), sp.Rational(1, 2), sp.Rational(1, 10))
normalized = sp.Matrix([
    [m0*weights[0], m1*weights[1]],
    [m1*weights[1], m2*weights[2]],
])
assert normalized.det() < 0

print("generic Katz binomial-Gram nonvanishing and normalization warning: passed")
