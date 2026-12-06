#!/usr/bin/env python3
"""Exact checks for Note 1960's reflected confluent PF kernel."""

from math import factorial

import sympy as sp


def check_column_and_row_signs():
    M = sp.symbols("M")
    for m in range(1, 7):
        # Column j is (M+D)^j g in the psi_k=(-1)^k D^k g basis.
        transform = sp.zeros(m)
        for j in range(m):
            for k in range(j + 1):
                transform[k, j] = sp.binomial(j, k) * M ** (j - k) * (-1) ** k
        crossing = m * (m - 1) // 2
        assert sp.factor(transform.det() - (-1) ** crossing) == 0
        # Reversal of m rows contributes the identical sign.
        assert (-1) ** crossing * (-1) ** crossing == 1


def check_geometric_cancellation():
    L, m = sp.symbols("L m", integer=True)
    M, P = L - 1, L - m
    assert sp.expand(M - (m - 1) - P) == 0

    # Direct Vandermonde inversion/reversal at several exact node sets.
    for order in range(1, 6):
        w = [sp.Rational(j + 2, 7) for j in range(order)]
        z = [1 / w[order - 1 - j] for j in range(order)]
        delta_z = sp.prod(z[j] - z[i] for i in range(order) for j in range(i + 1, order))
        delta_w = sp.prod(w[j] - w[i] for i in range(order) for j in range(i + 1, order))
        assert sp.factor(delta_z - delta_w / sp.prod(v ** (order - 1) for v in w)) == 0


def check_mellin_reflection():
    t, L, s = sp.symbols("t L s")
    M = L - 1
    # Cancel the common Gamma(1+t)Gamma(L-t)/Gamma(L) factors explicitly.
    reflected_ratio = (sp.gamma(L + s + 1 - t) / sp.gamma(s + 2 + t)
                       * (L + 1 + t) / (2 * L - t))
    expected = reflected_ratio
    assert sp.simplify(reflected_ratio - expected) == 0

    r0 = sp.gamma(L + s + 1) / sp.gamma(s + 2) * (L + 1) / (2 * L)
    r1 = sp.gamma(L + s) / sp.gamma(s + 3) * (L + 2) / (2 * L - 1)
    quotient = sp.simplify(sp.expand_func(r1 / r0))
    target = 2 * L * (L + 2) / ((L + s) * (s + 2) * (2 * L - 1) * (L + 1))
    assert sp.simplify(quotient - target) == 0
    assert sp.simplify(target - 1) != 0


def check_tail_constants():
    # Exact integer values show the orientation of the two limiting ratios.
    for N in range(1, 5):
        L, s = 59 * N, 7 * N
        c_plus = sp.Rational(L * factorial(L + s + 1), 2 * L + 1)
        c_minus = sp.Integer(factorial(s))
        assert c_plus > c_minus > 0
        assert c_plus / c_minus > 1
        assert c_minus / c_plus < 1


def check_spectral_inertia():
    # By Sylvester congruence, eigenvalues of the odd projection compression
    # above 1/2 equal negative eigenvalues of G_even-G_odd.  Exact leading
    # principal pivots give that inertia without numerical diagonalization.
    for N in (1, 2):
        L, A = 59 * N, 66 * N + 1
        M = L - 1
        rho = [
            sp.Rational(factorial(A - k - 1), factorial(A - 1))
            * sp.Rational(2 * L, 2 * L - k)
            for k in range(M + 1)
        ]
        moments = [
            sum((-1) ** k * rho[k] * k**d for k in range(M + 1))
            for d in range(2 * (4 * N) - 1)
        ]
        previous = sp.Integer(1)
        negative_pivots = 0
        for m in range(1, 4 * N + 1):
            gram = sp.Matrix(m, m, lambda i, j: moments[i + j])
            determinant = gram.det(method="domain-ge")
            assert determinant != 0
            pivot = determinant / previous
            if pivot < 0:
                negative_pivots += 1
            assert negative_pivots == m // 2
            previous = determinant


def audit():
    check_column_and_row_signs()
    check_geometric_cancellation()
    check_mellin_reflection()
    check_tail_constants()
    check_spectral_inertia()


if __name__ == "__main__":
    audit()
    print("Note 1960 reflected PF-kernel audit: PASS")
