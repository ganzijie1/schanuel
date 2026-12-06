"""Exact and numerical checks for Note 1682."""

import mpmath as mp
import sympy as sp


def check_polynomial_basis(max_d=6):
    beta, A = sp.symbols("beta A")
    for d in range(1, max_d + 1):
        polys = [
            sp.rf(beta + 1, i) * sp.rf(A - d - beta, d - i - 1)
            for i in range(d)
        ]
        coeff = sp.Matrix(
            [[sp.expand(polys[i]).coeff(beta, j) for i in range(d)]
             for j in range(d)]
        )
        expected = sp.prod((A - j) ** (d - j) for j in range(1, d))
        assert sp.factor(coeff.det() - expected) == 0


def closed_form(d, A, x, betas):
    exponent = sum(betas) + d * (1 - A) + d * (d - 1) / 2
    value = x ** exponent
    value *= mp.fprod(betas[j] - betas[i]
                      for i in range(d) for j in range(i + 1, d))
    value *= mp.fprod(
        mp.gamma(beta + 1) * mp.gamma(A - d - beta) / mp.gamma(A)
        for beta in betas
    )
    value *= mp.fprod((A - j) ** (d - j) for j in range(1, d))
    return value


def moment_determinant(d, A, x, betas):
    matrix = mp.matrix(d)
    for i in range(d):
        for j, beta in enumerate(betas):
            matrix[i, j] = (
                x ** (beta + i - A + 1)
                * mp.gamma(beta + i + 1)
                * mp.gamma(A - beta - i - 1)
                / mp.gamma(A)
            )
    return mp.det(matrix)


def check_numeric():
    mp.mp.dps = 70
    cases = [
        (2, mp.mpf("7.5"), mp.mpf("1.7"),
         [mp.mpf("0.2"), mp.mpf("1.1")]),
        (3, mp.mpf("10.25"), mp.mpf("2.3"),
         [mp.mpf("0.15"), mp.mpf("0.8"), mp.mpf("2.4")]),
        (4, mp.mpf("13.5"), mp.mpf("0.9"),
         [mp.mpf("0.1"), mp.mpf("0.7"), mp.mpf("1.6"), mp.mpf("3.2")]),
    ]
    for d, A, x, betas in cases:
        lhs = moment_determinant(d, A, x, betas)
        rhs = closed_form(d, A, x, betas)
        assert mp.almosteq(lhs, rhs, rel_eps=mp.mpf("1e-55"))
        assert lhs > 0


if __name__ == "__main__":
    check_polynomial_basis()
    check_numeric()
    print("coalesced beta-prime tower checks passed")
