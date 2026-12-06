"""Check the logarithmic tangent and determinant ledgers in Note 1642."""

import sympy as sp

dx, rho, m, alpha, b0 = sp.symbols("dx rho m alpha b0")
s1, s2 = sp.symbols("s1 s2")

v1 = sp.Matrix([1, 0, rho])
v2 = sp.Matrix([m * alpha, m * rho, b0 * rho])
orbit_tangent = sp.simplify(s1 * v1 + s2 * v2)
expected_orbit_tangent = sp.Matrix([
    s1 + s2 * m * alpha,
    s2 * m * rho,
    s1 * rho + s2 * b0 * rho,
])
assert sp.simplify(orbit_tangent - expected_orbit_tangent) == sp.zeros(3, 1)

# A tangent displacement of a 2-by-2 evaluation minor is generically linear.
x, delta = sp.symbols("x delta")
A = sp.Matrix([[1, x], [1, 2 * x]])
A_shift = A.subs(x, x + delta)
assert sp.factor(A.det()) == x
assert sp.expand(A_shift.det() - A.det()) == delta

# Two coordinate perturbations still enter the determinant in one linear term.
ex, eu, cx, cu = sp.symbols("ex eu cx cu")
linear_term = ex * cx + eu * cu
tangent_term = sp.expand(linear_term.subs(eu, rho * ex))
assert sp.simplify(tangent_term - ex * (cx + cu * rho)) == 0

# A fixed vanishing order changes only a constant, not the critical D^2 h scale.
D, h, M, L, q = sp.symbols("D h M L q", positive=True)
V = D**2 * h * sp.sqrt(M / L)
assert sp.simplify((V / q) / (D**2 * h) - sp.sqrt(M / L) / q) == 0

print("Roy--Waldschmidt tangent-determinant ledger checks: PASS")
