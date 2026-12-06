"""Verify that naive functorial amplification of the S-regulator is pure."""

import sympy as sp


x, y = sp.symbols("x y", nonzero=True)

for degree in range(1, 9):
    symmetric_eigenvalues = [x ** (degree - k) * y**k for k in range(degree + 1)]
    symmetric_determinant = sp.prod(symmetric_eigenvalues)
    expected = (x * y) ** (degree * (degree + 1) // 2)
    assert sp.simplify(symmetric_determinant - expected) == 0

for power in range(1, 9):
    # det(A tensor B)=det(A)^dim(B) det(B)^dim(A).
    tensor_determinant = (x * y) ** (power * 2 ** (power - 1))
    diagonal_entries = []
    for number_of_y in range(power + 1):
        diagonal_entries.extend(
            [x ** (power - number_of_y) * y**number_of_y]
            * sp.binomial(power, number_of_y)
        )
    assert sp.simplify(sp.prod(diagonal_entries) - tensor_determinant) == 0

print("naive symmetric- and tensor-power regulator determinants are pure powers")
