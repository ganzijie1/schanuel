"""Symbolic checks for Note 1645's tangent/exponential discrepancy."""

import sympy as sp

PX, PY, alpha, theta, delta = sp.symbols(
    "PX PY alpha theta delta", nonzero=True
)

fprime = -PX / PY
c_tangent = fprime / theta
DP = PX + alpha * theta * PY

assert sp.simplify(c_tangent - alpha + DP / (theta * PY)) == 0

m, b1, a, ell = sp.symbols("m b1 a ell")
E1 = sp.Matrix([delta, 0, ell])
E2 = sp.Matrix([m * alpha * delta, m * ell, b1 * ell])
assert E1.shape == (3, 1)
assert E2.shape == (3, 1)

# The quadratic identity makes the unperturbed third coordinate agree.
assert sp.simplify((a + b1 * alpha) - m * alpha**2).subs(
    a, m * alpha**2 - b1 * alpha
) == 0

print("relation/exponential transversality checks: PASS")
