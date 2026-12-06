#!/usr/bin/env python3
"""Exact checks for Note 1975's scalar counterexamples and block gate."""

import sympy as sp


def moments(n, K, maximum):
    return [sum((-1) ** k * sp.binomial(n, k) ** 2
                * sp.prod(K - t for t in range(k)) * k ** j
                for k in range(n + 1))
            for j in range(maximum + 1)]


def recurrence(n, K, d):
    x = sp.symbols("x")
    mu = moments(n, K, 2 * d + 1)
    norms = []
    alphas = []

    def functional(polynomial):
        polynomial = sp.Poly(polynomial, x)
        return sum(polynomial.coeff_monomial(x ** j) * mu[j]
                   for j in range(polynomial.degree() + 1))

    for degree in range(d):
        if degree == 0:
            polynomial = sp.Integer(1)
        else:
            gram = sp.Matrix([[mu[i + j] for j in range(degree)]
                              for i in range(degree)])
            rhs = sp.Matrix([-mu[i + degree] for i in range(degree)])
            coefficients = gram.inv() * rhs
            polynomial = x ** degree + sum(coefficients[j] * x ** j
                                            for j in range(degree))
        norm = sp.factor(functional(sp.expand(polynomial ** 2)))
        alpha = sp.factor(functional(sp.expand(x * polynomial ** 2)) / norm)
        norms.append(norm)
        alphas.append(alpha)

    betas = [None] + [sp.factor(norms[j] / norms[j - 1])
                      for j in range(1, d)]
    jacobi = sp.zeros(d)
    for j in range(d):
        jacobi[j, j] = alphas[j]
        if j + 1 < d:
            jacobi[j, j + 1] = 1
            jacobi[j + 1, j] = betas[j + 1]
    return jacobi, alphas, betas


def check_scalar_counterexamples_and_local_blocks():
    J, alphas, betas = recurrence(10, 10, 4)
    assert betas[2] == sp.Rational(
        7753930747442149030323617906037,
        2505897202372988834301018453316)
    assert betas[2] > 0

    J2, alphas2, _ = recurrence(5, 7, 4)
    assert alphas2[0] == sp.Rational(16625, 1506)
    assert alphas2[0] > 7

    for matrix, K in ((J, 10), (J2, 7)):
        C = sp.eye(4) - matrix / K
        for start in (0, 2):
            block = C[start:start + 2, start:start + 2]
            assert sp.trace(block) > 0
            assert block.det() > 0

    # The local 2 x 2 gate is not universal.  The lower block fails
    # positive stability even though the complete 4 x 4 matrix is the
    # relevant object for the even determinant problem.
    J3, _, _ = recurrence(4, 4, 4)
    C3 = sp.eye(4) - J3 / 4
    lower = C3[2:4, 2:4]
    assert sp.trace(lower) == sp.Rational(38919, 48880)
    assert lower.det() == -sp.Rational(727, 391040)


def check_block_comparison_lemma_instances():
    # Rational block-tridiagonal examples satisfying the comparison test.
    for coupling in (sp.Rational(1, 20), sp.Rational(1, 10)):
        C0 = sp.Matrix([[2, 1], [-1, 1]])
        C1 = sp.Matrix([[3, 2], [-2, 2]])
        U = sp.Matrix([[0, 0], [coupling, 0]])
        L = sp.Matrix([[0, coupling], [0, 0]])
        C = C0.row_join(U).col_join(L.row_join(C1))

        # These blocks already have positive symmetric parts with P=I.
        G = sp.eye(4)
        hermitian = C.T * G + G * C
        assert all(hermitian[:j, :j].det() > 0 for j in range(1, 5))

        a, b = sp.symbols("a b", positive=True)
        # Coefficient positivity is stronger here, while the lemma only needs values.
        polynomial = sp.Poly((a * sp.eye(4) + b * C).det(), a, b)
        assert all(coefficient > 0 for coefficient in polynomial.coeffs())


if __name__ == "__main__":
    check_scalar_counterexamples_and_local_blocks()
    check_block_comparison_lemma_instances()
    print("Note 1975 block-Jacobi gate checks: PASS")
