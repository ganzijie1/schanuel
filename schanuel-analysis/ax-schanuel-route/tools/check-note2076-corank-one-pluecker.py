#!/usr/bin/env python3
"""Exact Cauchy--Binet and rational-hyperplane checks for Note 2076."""

import sympy as sp


def signed_row_minors(A):
    n = A.rows
    return sp.Matrix([(-1)**i*A.extract(
        [r for r in range(n) if r != i], range(A.cols)).det()
                      for i in range(n)])


def signed_col_minors(M):
    n = M.cols
    return sp.Matrix([(-1)**i*M.extract(
        range(M.rows), [c for c in range(n) if c != i]).det()
                      for i in range(n)])


for n in range(2, 7):
    # Deterministic full-rank test matrices.
    A = sp.Matrix([[sp.Integer((i+2)*(j+3) + (i == j) + i**j)
                    for j in range(n-1)] for i in range(n)])
    if A.rank() < n-1:
        A[n-1, :] = sp.Matrix(1, n-1,
                              lambda _, j: sp.Integer((j+1)**(n-1)))
    assert A.rank() == n-1

    M = sp.Matrix([[sp.Integer((i+1)**j + (i == j))
                    for j in range(n)] for i in range(n-1)])
    if M.rank() < n-1:
        M = sp.Matrix.hstack(sp.eye(n-1), sp.ones(n-1, 1))
    assert M.rank() == n-1

    lam = signed_row_minors(A)
    k = signed_col_minors(M)
    assert (lam.T*A) == sp.zeros(1, n-1)
    assert M*k == sp.zeros(n-1, 1)
    assert sp.expand((M*A).det()-(lam.dot(k))) == 0

# Symbolic n=3 identity, guarding signs rather than only numeric examples.
a, b, c, d, e, f = sp.symbols("a b c d e f")
p, q, r, s, t, u = sp.symbols("p q r s t u")
A3 = sp.Matrix([[a, b], [c, d], [e, f]])
M3 = sp.Matrix([[p, q, r], [s, t, u]])
lam3 = signed_row_minors(A3)
k3 = signed_col_minors(M3)
assert sp.expand((M3*A3).det()-lam3.dot(k3)) == 0
assert sp.simplify(lam3.T*A3) == sp.zeros(1, 2)
assert sp.simplify(M3*k3) == sp.zeros(2, 1)

# A second independent left-kernel vector forces rank at most n-1.
J = sp.Matrix([[1, 0], [0, 1], [2, 3]])
left_kernel = J.T.nullspace()
assert J.rank() == 2 and len(left_kernel) == 1
Jdrop = sp.Matrix([[1, 0], [2, 0], [3, 0]])
assert Jdrop.rank() == 1 and len(Jdrop.T.nullspace()) == 2

print("Note 2076 checks passed: signed Pluecker kernels, exact "
      "Cauchy--Binet pairing, and the second-excess rank criterion.")
