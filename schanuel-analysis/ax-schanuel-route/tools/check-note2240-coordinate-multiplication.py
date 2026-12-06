from fractions import Fraction
import sympy as sp


# Two centers, three local jet rows per center. U=I+S is the same at both.
U = sp.Matrix([[1, 0, 0], [1, 1, 0], [0, 1, 1]])
assert U.det() == 1
assert all(x.q == 1 for x in U.inv())

b0, b1 = sp.Rational(3, 2), sp.Rational(3, 4)
M = sp.diag(b0 * U, b1 * U)

# A generic invertible selected minor B.
B = sp.Matrix([
    [2, 1, 0, 0, 1, 0],
    [0, 3, 1, 0, 0, 1],
    [1, 0, 2, 1, 0, 0],
    [0, 1, 0, 2, 1, 0],
    [1, 0, 1, 0, 3, 1],
    [0, 1, 0, 1, 0, 2],
])
assert B.det() != 0
Bi = M * B
C = Bi * B.adjugate()
assert C == B.det() * M

# Corresponding diagonal jet coordinates recover the center ratio.
for local in range(3):
    v = C[local, local]
    u = C[3 + local, 3 + local]
    assert sp.simplify((u - v) / v - (b1 / b0 - 1)) == 0

print("note2240 full-jet coordinate multiplication and adjugate Kummer ratio verified")
