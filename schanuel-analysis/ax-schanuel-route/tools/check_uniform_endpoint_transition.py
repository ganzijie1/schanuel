"""Exact numerical audit of the algebraic/period endpoint transition."""
import sympy as sp


x, y, e = sp.symbols("x y e")
S = sp.Matrix([[1, x, 0], [0, 1, x], [0, 0, 1]])
Q = sp.Matrix([[1, 0, 0]])
detS = S.det()
Sigma = S.col_join(-y * Q)
beta = (y * Q * S.adjugate()).row_join(sp.Matrix([[detS]]))
lam = sp.Matrix([[y * e, 0, 0, 1]])
R = y * (e * S[0, :] - Q)

assert all(sp.simplify(v) == 0 for v in beta * Sigma)
assert all(sp.simplify(v) == 0 for v in lam * Sigma - R)
rhs = (detS * (R * S.inv())).row_join(sp.zeros(1, 1))
assert all(sp.simplify(v) == 0 for v in (detS * lam - beta) - rhs)

print("uniform algebraic/period endpoint transition: passed")
