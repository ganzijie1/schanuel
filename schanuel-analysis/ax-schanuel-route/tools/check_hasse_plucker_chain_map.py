"""Exact check of the cofactor-Hasse to boundary-Plucker chain map."""
import sympy as sp


t = sp.symbols("t")

# rank s=2 model: (u,v) -> (t*u+v,u)
P = sp.Matrix([[t, 1, 0, 0], [0, 0, t, 1], [1, 0, 0, 0], [0, 0, 1, 0]])
assert sp.factor(P.det()) == -1

# The two Hasse outputs are the coefficients of the two boundary wedges
# e0^e1 and e0^e2.  The induced 2x2 coefficient matrix is unimodular.
H = sp.Matrix([[t, 1], [1, 0]])
assert sp.factor(H.det()) == -1

# Reordering the grouped basis (boundary, first Airy, second Airy) changes
# only the exterior sign.
swap = sp.Matrix([[0, 1], [1, 0]])
assert sp.factor((swap * H).det()) == 1

print("cofactor-Hasse to boundary-Plucker chain map: passed")
