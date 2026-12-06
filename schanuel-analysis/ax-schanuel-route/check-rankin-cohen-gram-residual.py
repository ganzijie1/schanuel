"""Compute the saturated Gram residual of the primitive theta transition."""

from math import prod

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


q_coefficients = [-2, 3, 3, -2]


def multiply(a: list[int], b: list[int]) -> list[int]:
    result = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            result[i + j] += ai * bj
    return result


def transition_matrix(r: int) -> sp.Matrix:
    matrix = sp.zeros(r + 2, r + 1)
    for j in range(r + 1):
        for i, value in (
            (j - 1, 2 * j),
            (j, r - 3 * j),
            (j + 1, 2 * r - 3 * j),
            (j + 2, 2 * j - 2 * r),
        ):
            if 0 <= i <= r + 1:
                matrix[i, j] += value
    return matrix


residuals = []
for r in range(1, 13):
    matrix = transition_matrix(r)
    smith = smith_normal_form(matrix, domain=ZZ)
    invariants = [abs(int(smith[i, i])) for i in range(r + 1)
                  if smith[i, i] != 0]
    finite_index = prod(invariants)
    gram = matrix.T * matrix

    if r % 3:
        pseudodeterminant = int(gram.det())
        kernel_covolume_squared = 1
    else:
        # rank=r in an (r+1)-dimensional domain.  The coefficient of x in
        # det(xI-G) is, up to sign, the product of the nonzero eigenvalues.
        characteristic = gram.charpoly().all_coeffs()
        pseudodeterminant = abs(int(characteristic[r]))
        kernel = [1]
        for _ in range(r // 3):
            kernel = multiply(kernel, q_coefficients)
        kernel_covolume_squared = sum(value * value for value in kernel)

    denominator = finite_index**2 * kernel_covolume_squared
    assert pseudodeterminant % denominator == 0
    residual = pseudodeterminant // denominator
    assert residual > 1
    residuals.append(residual)

assert residuals[:6] == [9, 2, 425, 4, 97, 478020]

print("saturated Gram residuals are integral and strictly above one through r=12")
