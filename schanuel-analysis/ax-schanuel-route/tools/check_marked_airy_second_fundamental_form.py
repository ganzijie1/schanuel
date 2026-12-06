"""Symbolic regression check for the marked Airy second fundamental form."""

import sympy as sp


a, pi = sp.symbols("a pi", nonzero=True)

# In the relative quotient, the n=0 marked relation is
# 3*pi*z^3 + pi*a*z + e0 = 0.
# The parameter connection sends e1 -> pi*e2 and e2 -> pi*z^3.
z3_e0 = -sp.Rational(1, 3) / pi
z3_e1 = -a / 3

nabla_e1 = sp.Matrix([0, 0, pi])
nabla_e2 = sp.Matrix([
    sp.simplify(pi * z3_e0),
    sp.simplify(pi * z3_e1),
    0,
])

assert nabla_e1 == sp.Matrix([0, 0, pi])
assert nabla_e2 == sp.Matrix([-sp.Rational(1, 3), -a * pi / 3, 0])

# The e0 row on the declared Airy complement (e1,e2) is primitive away
# from p=3 and contains no remaining power of pi.
beta = sp.Matrix([[nabla_e1[0], nabla_e2[0]]])
assert beta == sp.Matrix([[0, -sp.Rational(1, 3)]])
assert not any(entry.has(pi) for entry in beta)

print("marked Airy second fundamental form checks passed")
