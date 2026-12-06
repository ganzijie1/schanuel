"""Nonvanishing of the paired A_k/B_k determinant for full Padé staircases."""
import sympy as sp
from check_three_channel_pade_frame import pair, rows, x


def shifted_derivative(poly, order):
    return sp.expand(sum(sp.binomial(order, j) * sp.diff(poly, x, j) for j in range(order + 1)))


for n in (4, 6, 8, 10, 12):
    N = n - 1
    m = n - 3
    us = list(range(N, -1, -1))
    basis = [pair(u, N - u) for u in us]
    M = sp.Matrix([[rows(u, N, m)[r] for u in us] for r in range(n)])
    channels = []
    for index in range(n):
        weights = M.inv()[:, index]
        P = sp.expand(sum(weights[j] * basis[j][0] for j in range(n)))
        Q = sp.expand(sum(weights[j] * basis[j][1] for j in range(n)))
        channels.append((P, Q))

    matrix_rows = []
    for k in range(n // 2):
        matrix_rows.append([sp.diff(P, x, k).subs(x, 1) for P, Q in channels])
        matrix_rows.append([shifted_derivative(Q, k).subs(x, 1) for P, Q in channels])
    determinant = sp.Matrix(matrix_rows).det(method="domain-ge")
    assert determinant != 0

print("paired half-residual full-staircase determinants are nonzero: passed")
