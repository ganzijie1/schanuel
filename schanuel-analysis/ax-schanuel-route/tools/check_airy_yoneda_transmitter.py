"""Exact checks for the local Yoneda transmitter in Note 811."""

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


p = 7
mu = sp.symbols("mu")

# Specialize mu=p to expose the p^2 cyclic block, and compare with the split
# block.  The off-diagonal entry is the primitive Yoneda class.
Q = sp.Matrix([[p, 1], [0, p]])
S = sp.Matrix([[p, 0], [0, p]])
SQ = smith_normal_form(Q, domain=ZZ)
SS = smith_normal_form(S, domain=ZZ)

assert sorted(abs(int(SQ[i, i])) for i in range(2)) == [1, p * p]
assert sorted(abs(int(SS[i, i])) for i in range(2)) == [p, p]
assert Q.det() == S.det() == p * p

# At a general symbolic residual, the determinant is p*mu and the unit
# upper-right entry remains visible in the first determinantal ideal.
Qsym = sp.Matrix([[p, 1], [0, mu]])
assert sp.expand(Qsym.det() - p * mu) == 0
assert any(Qsym[i, j] == 1 for i in range(2) for j in range(2))

print("Airy Yoneda transmitter checks passed")
