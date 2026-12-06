"""Exact recurrence check for the local companion-entry quotient selector."""
import sympy as sp


delta, tau = sp.symbols("delta tau")
C = sp.Matrix([[0, 1], [-delta, tau]])
u0, u1 = sp.Integer(0), sp.Integer(1)
u = [u0, u1]
for n in range(1, 8):
    u.append(sp.expand(tau * u[-1] - delta * u[-2]))

for T in range(1, 8):
    M = sp.expand(C**T)
    assert sp.expand(M[0, 1] - u[T]) == 0
    assert sp.expand(M[0, 0] + delta * u[T - 1]) == 0
    assert sp.expand(M[1, 0] + delta * u[T]) == 0
    assert sp.expand(M[1, 1] - u[T + 1]) == 0

print("companion recurrence and local entry selector identities: passed")
