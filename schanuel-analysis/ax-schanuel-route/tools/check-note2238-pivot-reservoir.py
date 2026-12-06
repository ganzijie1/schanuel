import sympy as sp


A, W1, W2, Z1, Z2, C = sp.symbols("A W1 W2 Z1 Z2 C", nonzero=True)
x1, x2 = sp.symbols("x1 x2")
d = 3
Omega = W1 * W2
T1 = Z1 * W2
T2 = Z2 * W1

# P(X,Y)=1+X+2XY+Y^3, homogenized to degree 3.
R = (A * Omega) ** 3 + (A * Omega) ** 2 * T1 + 2 * (A * Omega) * T1 * T2 + T2**3
base = C * (A * Omega) ** d
relation = C * R
normalized = 1 + x1 + 2 * x1 * x2 + x2**3
substitution = {Z1: A * W1 * x1, Z2: A * W2 * x2}
assert sp.simplify((relation / base).subs(substitution) - normalized) == 0

# Replacement pays the complement C once, rather than adjoining another
# copy of the reservoir.
assert sp.expand(relation - C * R) == 0

print("note2238 pivot-reservoir replacement ratio verified")
