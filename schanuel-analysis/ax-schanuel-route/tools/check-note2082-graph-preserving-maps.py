#!/usr/bin/env python3
"""Finite algebra checks illustrating Theorem 1.1 of Note 2082."""

import sympy as sp

X1, X2, Y1, Y2 = sp.symbols("X1 X2 Y1 Y2", nonzero=True)

# Integral Kummer maps satisfy the graph equation formally.
M = sp.Matrix([[2, -1], [3, 4]])
x1, x2 = sp.symbols("x1 x2")
for row in range(2):
    additive = M[row, 0]*x1+M[row, 1]*x2
    toric_on_graph = sp.exp(x1)**M[row, 0]*sp.exp(x2)**M[row, 1]
    assert sp.simplify(toric_on_graph-sp.exp(additive)) == 0

# Laurent-polynomial unit model: a monomial has a Laurent monomial inverse.
monomial = sp.Integer(7)*Y1**3*Y2**-2
inverse = sp.Rational(1, 7)*Y1**-3*Y2**2
assert sp.simplify(monomial*inverse) == 1

# A nonlinear additive term cannot match the monomial toric character:
# already its logarithmic derivative differs.
t = sp.symbols("t")
P_nonlinear = 2*t+t**2
toric_log = 2*t
assert sp.diff(P_nonlinear, t) != sp.diff(toric_log, t)

# A nonzero algebraic translation would require an algebraic exponential;
# the checker records only the algebraic identity, while the exclusion is
# the Hermite--Lindemann theorem used in the note.
b = sp.symbols("b")
assert sp.simplify(sp.exp(2*x1+b)/(sp.exp(b)*sp.exp(2*x1))) == 1

# Kummer roots are correspondences, not regular Laurent monomials with
# integral exponent.
q = 3
assert sp.Rational(1, q) not in sp.Integers

print("Note 2082 checks passed: integral Kummer compatibility, Laurent "
      "units, nonlinear derivative failure, and the finite-cover boundary.")
