"""Exact block-conjugation check for the bordered companion Cech gluing."""
import sympy as sp


u = sp.symbols("u", nonzero=True)
h1, h2 = sp.symbols("h1 h2")
delta, tau = sp.symbols("delta tau")
C = sp.Matrix([[0, 1], [-delta, tau]])
h = sp.Matrix([[h1, h2]])
Phi = sp.Matrix.vstack(
    sp.Matrix.hstack(sp.Matrix([[1]]), h),
    sp.Matrix.hstack(sp.zeros(2, 1), C),
)
G = sp.diag(u, 1, 1)
conj = G * Phi * G.inv()
assert sp.simplify(conj[0, 0] - 1) == 0
assert sp.simplify(conj[0, 1] - u * h1) == 0
assert sp.simplify(conj[0, 2] - u * h2) == 0
assert all(sp.simplify(v) == 0 for v in conj[1:, 1:] - C)

print("bordered companion Cech gluing block identity: passed")
