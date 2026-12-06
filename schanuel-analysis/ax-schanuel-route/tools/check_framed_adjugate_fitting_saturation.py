"""Exact companion proof that the framed adjugate row generates Fitt_1."""
import sympy as sp


delta, tau = sp.symbols("delta tau")
C = sp.Matrix([[0, 1], [-delta, tau]])
u = [sp.Integer(0), sp.Integer(1)]
for n in range(1, 10):
    u.append(sp.expand(tau * u[-1] - delta * u[-2]))

for T in range(1, 9):
    M = sp.expand(C**T)
    r = sp.Matrix([[u[T + 1], -u[T]]])
    assert all(sp.simplify(v) == 0 for v in r * M - sp.Matrix([[M.det(), 0]]))
    assert sp.expand(M[0, 0] - (u[T + 1] - tau * u[T])) == 0
    assert sp.expand(M[1, 0] + delta * u[T]) == 0

print("framed adjugate row saturates the companion first Fitting ideal: passed")
