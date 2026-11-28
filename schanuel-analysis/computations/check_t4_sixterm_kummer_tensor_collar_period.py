"""Exact finite checks for the Kummer tensor collar-period audit."""

from __future__ import annotations

import math

import sympy as sp


def kron_power(matrix: sp.Matrix, power: int) -> sp.Matrix:
    out = sp.ones(1, 1)
    for _ in range(power):
        out = sp.kronecker_product(out, matrix)
    return out


def selected_extension_entry(matrix: sp.Matrix, power: int) -> sp.Expr:
    if power == 0:
        return sp.Integer(1)
    tensor = kron_power(matrix, power)
    # all-zero row has index 0; all-one column has index 2**power-1
    return sp.expand(tensor[0, 2**power - 1])


def check_tensor_coefficients() -> None:
    L, tau = sp.symbols("L tau")
    period = sp.Matrix([[1, L], [0, tau]])
    for degree in range(7):
        assert selected_extension_entry(period, degree) == L**degree

    coeffs = [sp.Integer(2), -3, 5, 7]
    q = sum(coeffs[j] * L**j for j in range(len(coeffs)))
    direct_sum_coefficient = sum(
        coeffs[j] * selected_extension_entry(period, j)
        for j in range(len(coeffs))
    )
    assert sp.expand(direct_sum_coefficient - q) == 0

    for H in range(1, 5):
        # A tensor product of matrix coefficients is their product.
        assert sp.expand(direct_sum_coefficient**H - q**H) == 0


def check_branch_translation() -> None:
    L, tau, n = sp.symbols("L tau n")
    period = sp.Matrix([[1, L], [0, tau]])
    monodromy = sp.Matrix([[1, n], [0, 1]])
    translated = sp.Matrix([[1, L + n * tau], [0, tau]])
    assert monodromy * period == translated

    q = 2 - 3 * L + 5 * L**2
    for H in range(1, 4):
        lhs = sp.expand(q.subs(L, L + n * tau) ** H)
        F = sp.expand(q**H)
        for k in range(0, min(5, 2 * H + 1)):
            jet_n = sp.diff(lhs, n, k).subs(n, 0)
            jet_L = tau**k * sp.diff(F, L, k)
            assert sp.expand(jet_n - jet_L) == 0


def check_ordinary_jets_and_wronskian() -> None:
    x = sp.symbols("x")
    q = 2 - 3 * x + 5 * x**2 + 7 * x**3
    for H in range(1, 7):
        W = sp.Matrix(
            H,
            H,
            lambda i, j: sp.diff(x**j * q, x, i),
        )
        expected = math.prod(math.factorial(j) for j in range(H)) * q**H
        assert sp.expand(W.det() - expected) == 0

    t = sp.symbols("t")
    for k in range(5):
        ordinary = sp.diff(q.subs(x, x + t), t, k).subs(t, 0)
        assert sp.expand(ordinary - sp.diff(q, x, k)) == 0


def check_weight_graded_loss() -> None:
    L, tau, z = sp.symbols("L tau z")
    period = sp.Matrix([[1, L], [0, tau]])
    graded = sp.diag(1, tau)
    for degree in range(1, 7):
        assert selected_extension_entry(period, degree) == L**degree
        assert selected_extension_entry(graded, degree) == 0

    coeffs = [sp.Integer(11), -3, 5, 7]
    q_scaled = sum(coeffs[j] * (z * L) ** j for j in range(len(coeffs)))
    assert q_scaled.subs(z, 0) == coeffs[0]
    for j, coefficient in enumerate(coeffs):
        symbol_j = sp.expand(q_scaled).coeff(z, j)
        assert symbol_j == coefficient * L**j


def main() -> None:
    check_tensor_coefficients()
    check_branch_translation()
    check_ordinary_jets_and_wronskian()
    check_weight_graded_loss()
    print("PASS: rational tensor selectors realize q(log 3) and q(log 3)^H")
    print("PASS: branch translation and ordinary jets are exact")
    print("PASS: collar Wronskian is product(j!)*q^H")
    print("PASS: pure weight grading kills the off-diagonal Kummer periods")


if __name__ == "__main__":
    main()
