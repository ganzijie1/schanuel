"""Exact check of the residual-compatible same-line elimination criterion."""
import sympy as sp


mu = sp.symbols("mu")
a, b, c, d = sp.symbols("a b c d")
P0, P1, nu0, nu1 = sp.symbols("P0 P1 nu0 nu1")
A = sp.Matrix([[a, b], [c, d]])
P = sp.Matrix([P0, P1])
N = sp.Matrix([nu0, nu1])
S = N + mu * P

det_PN = sp.Matrix.hstack(P, N).det()
det_PS = sp.Matrix.hstack(P, S).det()
assert sp.expand(det_PS - det_PN) == 0

det_AP_AN = sp.Matrix.hstack(A * P, A * N).det()
det_AP_AS = sp.Matrix.hstack(A * P, A * S).det()
assert sp.factor(det_AP_AN - (A.det() * det_PN)) == 0
assert sp.factor(det_AP_AS - (A.det() * det_PS)) == 0
assert sp.factor(det_AP_AS - det_AP_AN) == 0

print("same-line residual-compatible elimination criterion: passed")
