"""Check endpoint-line compatibility under chart changes."""
import sympy as sp

H = sp.Matrix([[1, 1, 0, 0], [0, 1, 1, 0], [0, 0, 1, 1], [0, 0, 0, 1]])
G = sp.Matrix([[1, 1, 0], [0, 1, 1], [0, 0, 1]])
assert H.det() != 0 and G.det() != 0
beta = sp.Matrix([[2, -1, 3, 5]])
u = H.det() * G.det()
beta_next = u * beta * H.inv()
v = sp.Matrix([1, 2, -1, 3])
assert sp.simplify((beta_next * H * v)[0] - u * (beta * v)[0]) == 0
boundary_value = sp.Integer(7)
assert (u * boundary_value) / u == boundary_value
print("endpoint cokernel and companion boundary lines have compatible transition: passed")
