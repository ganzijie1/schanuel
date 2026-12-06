#!/usr/bin/env python3
"""Exact symbolic audit for Note 1488's excess-curvature counterexample."""

import sympy as sp


u, kappa = sp.symbols("u kappa")
x1, x2 = u, u**2
y1, y2 = 1 + 2 * u, 1 + u + kappa * u**2


def at_zero(expr):
    return sp.simplify(expr.subs(u, 0))


# Logarithmic residual derivatives A_i=d(log y_i-x_i)/du.
A1 = sp.diff(y1, u) / y1 - sp.diff(x1, u)
A2 = sp.diff(y2, u) / y2 - sp.diff(x2, u)
A = sp.Matrix([A1, A2])
lam = sp.Matrix([-A2, A1])
assert sp.simplify((lam.T * A)[0]) == 0
assert [at_zero(A1), at_zero(A2)] == [1, 1]
assert [at_zero(lam[0]), at_zero(lam[1])] == [-1, 1]

# II=lambda dot h'', and differentiated lambda*A=0 is Weingarten.
h1_second = sp.diff(A1, u)
h2_second = sp.diff(A2, u)
II = sp.factor(-A2 * h1_second + A1 * h2_second)
weingarten = sp.simplify(sp.diff(lam, u).dot(A) + II)
assert weingarten == 0
assert sp.factor(at_zero(II)) == 2 * kappa + 1
assert at_zero(II.subs(kappa, sp.Rational(-1, 2))) == 0
assert at_zero(II.subs(kappa, 0)) == 1

# Same point and tangent for all kappa; tangent is not in D_p.
point = [at_zero(z) for z in (x1, x2, y1, y2)]
tangent = [at_zero(sp.diff(z, u)) for z in (x1, x2, y1, y2)]
assert point == [0, 0, 1, 1]
assert tangent == [1, 0, 2, 1]
D1 = sp.Matrix([1, 0, 1, 0])
D2 = sp.Matrix([0, 1, 0, 1])
assert sp.Matrix.hstack(D1, D2, sp.Matrix(tangent)).rank() == 3

# The first Gamma equation has a simple zero, hence the intersection is
# isolated and reduced at u=0.
gamma_residual = y1 - sp.exp(x1)
assert at_zero(gamma_residual) == 0
assert at_zero(sp.diff(gamma_residual, u)) == 1

# Every nonzero rank-one integer quotient has nonconstant additive part.
m1, m2 = sp.symbols("m1 m2")
quotient_x = sp.Poly(m1 * x1 + m2 * x2, u)
assert quotient_x.nth(1) == m1 and quotient_x.nth(2) == m2

# Multiplicative freeness for kappa=0 and -1/2 follows from disjoint root
# supports.  Check square-free numerators and pairwise gcd one.
for kval in (sp.Rational(0), sp.Rational(-1, 2)):
    yy1 = sp.Poly(y1, u, domain=sp.QQ)
    yy2 = sp.Poly(y2.subs(kappa, kval), u, domain=sp.QQ)
    assert sp.gcd(yy1, yy2).degree() == 0
    assert sp.gcd(yy1, yy1.diff()).degree() == 0
    assert sp.gcd(yy2, yy2.diff()).degree() == 0

# A fixed invariant tangent vector cannot lie in every tangent line.  Since
# the first component of the displayed generator is 1, the scalar would be
# constant; the second component 2u then forces that scalar to be zero.
c, b1, b2 = sp.symbols("c b1 b2")
equations = sp.Poly(b1 - c, u), sp.Poly(b2 - 2 * u * c, u)
solution = sp.solve(
    [coef for poly in equations for coef in poly.all_coeffs()],
    [b1, b2, c],
    dict=True,
)
assert solution == [{b1: 0, b2: 0, c: 0}]

# The excess-normal displacement between kappa and zero has nonzero pairing
# with lambda=(-1,1): only y2'' changes, by 2*kappa.
second_displacement = sp.Matrix([0, 0, 0, 2 * kappa])
eta_at_p = sp.Matrix([-1, 1])  # coefficients on (dy1/y1-dx1,dy2/y2-dx2)
assert sp.simplify(eta_at_p[1] * second_displacement[3]) == 2 * kappa

print(
    "PASS: logarithmic Weingarten equation, arbitrary excess curvature, "
    "clean intersection, rotund quotients, freeness, and finite-stabilizer test"
)
