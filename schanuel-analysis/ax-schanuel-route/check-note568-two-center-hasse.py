"""Exact symbolic checks for Note 568."""

import sympy as sp


z, w = sp.symbols("z w")


def hasse_matrix(m: int, n: int) -> sp.Matrix:
    size = m + n
    rows = []
    for center, multiplicity in ((z, m), (w, n)):
        for derivative in range(multiplicity):
            rows.append(
                [
                    sp.binomial(degree, derivative)
                    * center ** (degree - derivative)
                    if degree >= derivative
                    else 0
                    for degree in range(size)
                ]
            )
    return sp.Matrix(rows)


for m in range(1, 5):
    for n in range(1, 5):
        determinant = sp.factor(hasse_matrix(m, n).det())
        assert sp.expand(determinant - (w - z) ** (m * n)) == 0

r_z, r_prime, b = sp.symbols("R_z R_prime b")
bordered = sp.Matrix(
    [[1, z, r_z], [1, b, 0], [0, 1, r_prime]]
).det()
assert sp.expand(bordered - (r_z + (b - z) * r_prime)) == 0

print("note 568 two-center Hasse checks passed")
