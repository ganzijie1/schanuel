#!/usr/bin/env python3
"""Matrix and exterior-product checks for Note 2085."""

import sympy as sp

# Residual pullback omega'=Q omega+q theta.
Q = sp.Matrix([[1, 2], [-1, 3], [4, 0]])
q = sp.Matrix([2, -3, 5])
lam_target = sp.Matrix([1, sp.sqrt(2), sp.sqrt(3)])

old_coeff = Q.T*lam_target
new_coeff = (lam_target.T*q)[0]
assert sp.simplify(new_coeff-(2-3*sp.sqrt(2)+5*sp.sqrt(3))) == 0
assert sp.simplify(new_coeff) != 0

# The wedge identity in a three-dimensional conormal model.
eta = sp.Matrix([1, 0, 0])
theta = sp.Matrix([0, 1, 1])
a, c = sp.symbols("a c", nonzero=True)
eta_prime = a*eta+c*theta
wedge_coordinates = sp.Matrix([
    eta[0]*eta_prime[1]-eta[1]*eta_prime[0],
    eta[0]*eta_prime[2]-eta[2]*eta_prime[0],
    eta[1]*eta_prime[2]-eta[2]*eta_prime[1],
])
expected = c*sp.Matrix([1, 1, 0])
assert sp.simplify(wedge_coordinates-expected) == sp.zeros(3, 1)

# Collapse theta into the old line kills the wedge exactly.
rho = sp.symbols("rho")
theta_collapsed = rho*eta
eta_prime_collapsed = a*eta+c*theta_collapsed
assert eta.cross(eta_prime_collapsed) == sp.zeros(3, 1)

# Two independent left kernels correspond to rank loss.
J_full = sp.Matrix([[1, 0], [0, 1], [1, 1]])
J_drop = sp.Matrix([[1, 0], [2, 0], [3, 0]])
assert len(J_full.T.nullspace()) == 1
assert len(J_drop.T.nullspace()) == 2

print("Note 2085 checks passed: residual pullback, forced nonzero scalar, "
      "second-excess wedge, and the exact cancellation alternative.")
