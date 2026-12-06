"""Exact truncated-jet checks for Note 808's analytic multiplier."""

import sympy as sp


def toeplitz_multiplier(coeffs, order):
    rank = coeffs[0].rows
    out = sp.zeros(rank * order)
    for i in range(order):
        for j in range(i + 1):
            block = coeffs[i - j] if i - j < len(coeffs) else sp.zeros(rank)
            out[rank * i : rank * (i + 1), rank * j : rank * (j + 1)] = block
    return out


# A polynomial integral gauge with constant term I.  Its inverse modulo u^T
# is generated recursively and must give the inverse block Toeplitz matrix.
I = sp.eye(2)
A = sp.Matrix([[1, 2], [3, 5]])
B = sp.Matrix([[2, -1], [4, 3]])
coeffs = [I, A, B]

for order in range(1, 8):
    inverse = [I]
    for n in range(1, order):
        term = sp.zeros(2)
        for j in range(1, min(n, len(coeffs) - 1) + 1):
            term += coeffs[j] * inverse[n - j]
        inverse.append(-term)

    T = toeplitz_multiplier(coeffs, order)
    Tinv = toeplitz_multiplier(inverse, order)
    assert T.det() == 1
    assert T * Tinv == sp.eye(2 * order)
    assert Tinv * T == sp.eye(2 * order)

print("horizontal jet gauge checks passed")
