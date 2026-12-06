#!/usr/bin/env python3
"""Exact algebra checks for Note 2087."""

import sympy as sp


a, b, c, ap, bp, cp = sp.symbols("a b c ap bp cp")


def U(x, y, z):
    return sp.Matrix([[1, x, z], [0, 1, y], [0, 0, 1]])


g = U(a, b, c)
h = U(ap, bp, cp)
commutator = sp.simplify(g * h * g.inv() * h.inv())
assert commutator == U(0, 0, sp.expand(a * bp - ap * b))

# Curvature/noncollapse are logically different: a positive Hermitian norm
# can be nonzero on a vector whose quotient by the old line is zero.
eta = sp.Matrix([1, 0])
hermitian_gram = sp.diag(2, 3)
assert (eta.T * hermitian_gram * eta)[0] == 2
quotient_coordinate = eta[1]
assert quotient_coordinate == 0

# A central quotient kills precisely the commutator components lying in the
# old central line.  In a two-dimensional center this is the second
# coordinate test.
old_component, residual_component = sp.symbols(
    "old_component residual_component"
)
central_commutator = sp.Matrix([old_component, residual_component])
quotient_commutator = central_commutator[1]
assert quotient_commutator == residual_component

print("Note 2087 checks passed: curvature blind spot and Heisenberg quotient certificate.")

