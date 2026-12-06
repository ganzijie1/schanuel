#!/usr/bin/env python3
"""Exact rational-rank and determinant checks for Note 2074."""

import sympy as sp

A = sp.eye(2)
K = sp.Matrix([[1, 0, 2, -3], [0, 1, -1, 4]])
R = A*K
assert R.rank() == K.rank() == 2
assert A.nullspace() == []

alpha = sp.sqrt(2)
residues_E = [1, alpha, 2-alpha, -3+4*alpha]
assert all(sp.simplify(v) != 0 for v in residues_E)

A2 = sp.Matrix([[1, 2, 3], [0, 1, 1]])
K2 = sp.eye(3)
R2 = A2*K2
assert K2.rank() == 3 and R2.rank() == 2
assert len(A2.nullspace()) == 1

B = sp.Matrix([[2, 1], [5, 3]])
C = sp.Matrix([[1, 4], [2, 7]])
assert (B*C).det() == B.det()*C.det()

m = [sp.Integer(-2), sp.Integer(0), sp.Integer(3), sp.Integer(5)]
nu = len(m)-1
V = sp.Matrix([[mj**s/sp.factorial(s) for s in range(nu+1)] for mj in m])
expected = sp.prod(m[j]-m[i] for i in range(len(m))
                   for j in range(i+1, len(m))) / sp.prod(
                       sp.factorial(s) for s in range(nu+1))
assert sp.simplify(V.det()-expected) == 0
assert V.det() != 0

for M in range(1, 30):
    for N in range(1, 6):
        gmin = (M+N-1)//N
        assert N*gmin >= M
        assert gmin == 0 or N*(gmin-1) < M

print("Note 2074 checks passed: Weil-restricted rank, false scalar wedges, "
      "determinant factorization, jet Vandermonde, and theta degree ledger.")
