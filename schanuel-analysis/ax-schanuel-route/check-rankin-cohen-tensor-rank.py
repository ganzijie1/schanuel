"""Verify tensor-rank and critical determinant factorization for RC kernels."""

import random

import sympy as sp


random.seed(475)
for n in range(2, 9):
    for r in range(0, n + 1):
        U = sp.Matrix(n, r + 1, lambda _i, _s: random.randint(-9, 9))
        V = sp.Matrix(n, r + 1, lambda _j, _s: random.randint(-9, 9))
        B = U * V.T

        if r < n - 1:
            assert B.rank() <= r + 1 < n
            assert B.det() == 0
        elif r == n - 1:
            assert B.det() == U.det() * V.det()

# The first bracket is visibly a difference of two outer products.
n = 5
a = sp.Matrix(n, 1, lambda i, _: sp.Symbol(f"a{i}"))
da = sp.Matrix(n, 1, lambda i, _: sp.Symbol(f"da{i}"))
b = sp.Matrix(n, 1, lambda j, _: sp.Symbol(f"b{j}"))
db = sp.Matrix(n, 1, lambda j, _: sp.Symbol(f"db{j}"))
W = a * db.T - da * b.T
assert W.rank() <= 2
assert W.det() == 0

print("Rankin--Cohen tensor-rank obstruction and critical factorization verified")
