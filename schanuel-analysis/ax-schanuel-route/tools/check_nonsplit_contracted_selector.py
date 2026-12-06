"""Check residual cancellation and the high quotient in one nonsplit map."""
import sympy as sp


p0, p1, n0, n1, mu = sp.symbols("p0 p1 n0 n1 mu")
P = sp.Matrix([p0, p1])
nu = sp.Matrix([n0, n1])
s = nu + mu * P
X = sp.Matrix.hstack(P, s)
X0 = sp.Matrix.hstack(P, nu)

delta, tau = sp.symbols("delta tau")
C = sp.Matrix([[0, 1], [-delta, tau]])
A = (C**3).adjugate()
assert sp.factor((A * X).det() - (A * X0).det()) == 0
assert sp.factor((A * X).det() - A.det() * X0.det()) == 0

# In the selected DVR normal form the same matrix retains the high quotient.
p = 7
a, b = 2, 5
M = sp.diag(p**a, p**b)
H = sp.Matrix([[1, 1], [1, 0]])
W = H * M
J = sp.gcd_list([abs(int(z)) for z in W])
D = abs(int(W.det()))
assert J == p**a
assert D // J == p**b

print("nonsplit contraction preserves residual cancellation and high slope: passed")
