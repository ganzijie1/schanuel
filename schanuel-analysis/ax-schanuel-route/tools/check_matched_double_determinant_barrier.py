"""Checks that the matched double determinant forgets its cross-class."""
import sympy as sp


a, b, c, d = sp.symbols("a b c d")
u, v, w, z = sp.symbols("u v w z")
K = sp.Matrix([[a, b], [c, d]])
D = sp.Matrix([[u, v], [w, z]])
zero = sp.zeros(2)
matched = K.row_join(zero).col_join(D.row_join(K))

assert sp.factor(matched.det() - K.det()**2) == 0
assert matched.det().free_symbols.isdisjoint({u, v, w, z})

cross = K.adjugate()*D
assert not cross.free_symbols.isdisjoint({u, v, w, z})

# Quotient determinant identity in a source basis B=[I,0].
A = sp.Matrix(2, 4, sp.symbols("x0:8"))
B = sp.eye(2).row_join(sp.zeros(2))
left = A*matched
assert sp.factor(left.col_join(B).det() - K.det()*A.col_join(B).det()) == 0

print("matched Katz double is nonsplit but its determinant factorizes: passed")
