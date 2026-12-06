"""Filtered asymmetric column changes preserve all Pade remainder rows."""
import sympy as sp


Eexp = sp.symbols("E")
# Work in a basis where the retained denominator flag is B=[I_s,0].
B = sp.Matrix([[1, 0, 0, 0], [0, 1, 0, 0]])
A = sp.Matrix(2, 4, sp.symbols("a0:8"))
C = sp.Matrix([[2, 1], [1, 1]])
D = sp.Matrix([[1, 0], [2, 1]])
Q = sp.Matrix([[3, 1], [1, 1]])
W = C.row_join(sp.zeros(2, 2)).col_join(D.row_join(Q))
assert B * W == C * B

R = A - Eexp * B
left = A * W
bottom = B
transformed = R * W
det_algebraic = sp.factor(left.col_join(bottom).det())
det_small = sp.factor(transformed.col_join(bottom).det())
assert sp.factor(det_algebraic - det_small) == 0

# Only the quotient block Q acts on the paired determinant.
original = sp.factor(A.col_join(B).det())
assert sp.factor(det_algebraic - Q.det() * original) == 0

print("filtered asymmetric Pade/theta chain map preserves small rows and selects the quotient block: passed")
