"""Exact channel transition determinant for Hasse splitter times adjugate."""
import sympy as sp


t, delta, tau = sp.symbols("t delta tau")
C = sp.Matrix([[0, 1], [-delta, tau]])
H = sp.Matrix([[t, 1], [1, 0]])
W = H * C.adjugate()
assert sp.factor(H.det()) == -1
assert sp.factor(W.det() + C.det()) == 0

a, b = sp.symbols("a b", nonzero=True)
Hfrac = sp.Matrix([[a / b, 1], [1, 0]])
Wfrac = Hfrac * C.adjugate()
assert sp.factor(Wfrac.det() + C.det()) == 0
assert all(sp.denom(entry).as_powers_dict().get(b, 0) <= 1 for entry in Wfrac)

print("Hasse-adjugate channel transition has unit-times-determinant form: passed")
