"""Exact block-adjugate alignment of the framed Plucker row."""
import sympy as sp


delta, tau, h1, h2 = sp.symbols("delta tau h1 h2")
C = sp.Matrix([[0, 1], [-delta, tau]])
h = sp.Matrix([[h1, h2]])
M = sp.Matrix.vstack(
    sp.Matrix.hstack(sp.Matrix([[1]]), h),
    sp.Matrix.hstack(sp.zeros(2, 1), C),
)
adj_expected = sp.Matrix.vstack(
    sp.Matrix.hstack(C.det() * sp.Matrix([[1]]), -h * C.adjugate()),
    sp.Matrix.hstack(sp.zeros(2, 1), C.adjugate()),
)
assert all(sp.simplify(v) == 0 for v in M.adjugate() - adj_expected)

# A unit Yoneda row h=(1,0) selects the first adjugate row.
selected = (sp.Matrix([[1, 0]]) * C.adjugate())
assert selected == sp.Matrix([[tau, -1]])

print("framed block cofactor aligns with the companion adjugate row: passed")
