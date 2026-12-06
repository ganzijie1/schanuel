import sympy as sp

A = sp.Matrix([[1, 0], [0, 1], [1, 1]])
B = sp.Matrix([[0, 0], [0, 0], [-1, -1]])

assert A.rank() == 2
assert A.nullspace() == []
assert (A + B).rank() == 2
left = (A + B).T.nullspace()
assert left == [sp.Matrix([0, 0, 1])]

print("Note 2290 verified: a one-dimensional left excess coexists with full additive column rank.")
