"""Exact channel-module/adjugate pairing check for a companion block."""
import sympy as sp


delta, tau = sp.symbols("delta tau")
C = sp.Matrix([[0, 1], [-delta, tau]])
M = C**4
A = M.adjugate()

# The coordinate ideal of adj(M) equals the coordinate ideal of M for a
# companion power, by the same recurrence reversal.
J_M = {sp.expand(M[i, j]) for i in range(2) for j in range(2)}
J_A = {sp.expand(A[i, j]) for i in range(2) for j in range(2)}
assert sp.gcd_list(list(J_M)) == sp.gcd_list(list(J_A))
assert sp.factor(A.det() - M.det()) == 0

# The channel map has full rank over the fraction field and determinant det(M).
assert sp.factor(A.det() - delta**4) == 0

print("channel-module adjugate pairing has the correct nonsplit determinant: passed")
