import sympy as sp


x, z = sp.symbols("x z", nonzero=True)


def translation_matrix(n, x_value):
    return sp.Matrix([
        [x_value ** (j - i) / sp.factorial(j - i) if j >= i else 0 for j in range(n)]
        for i in range(n)
    ])


def exp_minus_matrix(n):
    return sp.Matrix([
        [(-1) ** (i - j) * sp.binomial(i, j) if i >= j else 0 for j in range(n)]
        for i in range(n)
    ])


cases = [(r, x) for r in range(1, 4)] + [(r, sp.Rational(2)) for r in range(4, 9)]
for r, x_value in cases:
    n = 2 * r
    Afull = translation_matrix(n, x_value)
    T = exp_minus_matrix(n)
    S = Afull * T
    B = S[:r, :]
    A = Afull[:r, :]
    Sinv = sp.simplify(S.inv())
    assert sp.simplify(B * Sinv - sp.eye(r).row_join(sp.zeros(r))) == sp.zeros(r, n)
    ASinv = sp.simplify(A * Sinv)
    A0 = ASinv[:, :r]
    P = ASinv[:, r:]
    R = A - z * B
    assert sp.simplify(R * Sinv - (A0 - z * sp.eye(r)).row_join(P)) == sp.zeros(r, n)
    F = A.col_join(B)
    assert sp.simplify(P.det() - (-1) ** r * F.det()) == 0
    assert sp.simplify(P.det()) != 0


print("full-staircase remainder is invertible on the denominator-flag quotient: passed")
