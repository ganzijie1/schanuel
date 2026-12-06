from math import gcd

import sympy as sp


S = sp.symbols("S")


def audit(C, u, v, Q, p):
    m = C.rows
    assert C.cols == m and u.rows == m and v.rows == m
    assert gcd(Q, p) == 1
    R = u * v.T
    lhs = sp.expand((Q * C + p * R).det())
    A = (v.T * C.adjugate() * u)[0]
    B = C.det()
    rhs = Q ** (m - 1) * (Q * B + p * A)
    assert sp.expand(lhs - rhs) == 0
    pencil = sp.Poly(sp.expand((C + S * R).det()), S)
    assert pencil.degree() <= 1
    assert pencil.coeff_monomial(S) == A
    assert pencil.coeff_monomial(1) == B
    assert lhs % (Q ** (m - 1)) == 0


examples = [
    (sp.Matrix([[2, 1], [3, 4]]), sp.Matrix([1, 2]), sp.Matrix([3, -1]), 7, 3),
    (sp.Matrix([[1, 2, 0], [0, 3, 1], [2, 0, 5]]), sp.Matrix([1, -1, 2]), sp.Matrix([2, 3, 1]), 11, 4),
    # Singular C checks the adjugate formulation without C^{-1}.
    (sp.Matrix([[1, 2, 3], [2, 4, 6], [0, 1, 1]]), sp.Matrix([1, 0, 2]), sp.Matrix([3, 1, -1]), 5, 2),
]

for args in examples:
    audit(*args)

# Verify the Cayley coefficient is an outer product in representative orders.
for q in (2, 3):
    for m in range(1, 7):
        n, h = 2, 3
        coeff = sp.Matrix(m, m, lambda i, j:
            q ** (2 * (n + i + j) + 1) * (1 - q * q) ** h)
        assert coeff.rank() == 1

print("PASS note2178: rank-one period borders recover Q^(m-1) exactly and Cayley coefficients have rank one")

