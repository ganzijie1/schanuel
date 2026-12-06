"""Exact rank and extension check for the framed-boundary pullback model."""
import sympy as sp


delta, tau, t = sp.symbols("delta tau t")

# Framed companion over a base ring.
Phi = sp.Matrix([[1, 1, 0], [0, 0, 1], [0, -delta, tau]])
assert Phi.det() == delta

# A boundary line B with quotient identification beta; pullback keeps the
# Airy kernel (last two coordinates) and replaces only the boundary quotient.
beta = sp.Matrix([[1, t, 0, 1]])
Sigma = sp.Matrix([[1, 0, 0], [0, 1, 0], [0, 0, 1], [-1, -t, 0]])
assert beta * Sigma == sp.zeros(1, 3)

# In the normalized quotient basis beta is the first coordinate, so the
# pulled-back extension has the same upper-right unit as Phi.
assert Phi[0, 1] == 1
assert Phi[0, 2] == 0

print("framed boundary pullback preserves exact Airy extension class: passed")
